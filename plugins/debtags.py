# Add debtags tags to the index

import re, os, os.path
from debian_bundle import debtags

DEBTAGSDB = "/var/lib/debtags/package-tags"

class Debtags:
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
        return os.path.getmtime(DEBTAGSDB)

    def init(self, progress):
        """
        If needed, perform long initialisation tasks here.

        The progress indicator can be used to report progress.
        """
        self.db = debtags.DB()
        # Read full database, skipping special and todo tags
        tagFilter = re.compile(r"^special::.+$|^.+::TODO$")
        self.db.read(open(DEBTAGSDB, "r"), lambda x: not tagFilter.match(x))

    def index(self, document, pkg):
        """
        Update the document with the information from this data source.

        document  is the document to update
        pkg       is the python-apt Package object for this package
        """
        for tag in self.db.tagsOfPackage(pkg.name):
            document.add_term("XT"+tag)

def init(info):
    """
    Create and return the plugin object.

    info is a dictionary with useful information.

    Currently it contains the following values:

    "values": a dict mapping index mnemonics to index numbers
    """
    return Debtags()
