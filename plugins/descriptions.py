import apt
import xapian
import re
import os, os.path

class Descriptions:
    def timestamp(self):
        """
        Report the last modified timestamp of this data source.

        This will be used to see if we need to update the database or not.

        Note that this method can be called before init.  The idea is that, if
        this plugin is not needed, then the long initialisation can just be
        skipped.

        A return value of 0 means that this data source is either missing or
        always up to date.
        """
        file = apt.apt_pkg.Config.FindFile("Dir::Cache::pkgcache")
        return os.path.getmtime(file)

    def init(self, progress):
        """
        If needed, perform long initialisation tasks here.

        The progress indicator can be used to report progress.
        """
        self.stemmer = xapian.Stem("english")
        self.indexer = xapian.TermGenerator()
        self.indexer.set_stemmer(self.stemmer)

    def index(self, document, pkg):
        """
        Update the document with the information from this data source.

        document  is the document to update
        pkg       is the python-apt Package object for this package
        """
        self.indexer.set_document(document)

        # Index the record
        self.indexer.index_text_without_positions(pkg.name)
        self.indexer.index_text_without_positions(pkg.rawDescription)

def init(info):
    """
    Create and return the plugin object.

    info is a dictionary with useful information.

    Currently it contains the following values:

    "values": a dict mapping index mnemonics to index numbers
    """
    return Descriptions()
