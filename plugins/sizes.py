import apt
import xapian
import os, os.path

class Sizes:
    def __init__(self, values):
        # Read the value indexes we will use
        self.val_inst_size = values.get("installedsize", -1)
        self.val_pkg_size = values.get("packagesize", -1)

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

    def doc(self):
        """
        Return documentation information for this data source.

        The documentation information is a dictionary with these keys:
          name: the name for this data source
          shortDesc: a short description
          fullDoc: the full description as a chapter in ReST format
        """
        return dict(
            name = "Sizes",
            shortDesc = "package sizes indexed as values",
            fullDoc = """
            The Sizes data source indexes the package size and the installed
            size as the ``packagesize`` and ``installedsize`` Xapian values.
            """
        )

    def init(self, progress):
        """
        If needed, perform long initialisation tasks here.

        The progress indicator can be used to report progress.
        """
        pass

    def index(self, document, pkg):
        """
        Update the document with the information from this data source.

        document  is the document to update
        pkg       is the python-apt Package object for this package
        """
        try:
            instSize = pkg.installedSize
            pkgSize = pkg.packageSize
        except:
            return

        if self.val_inst_size != -1:
            document.add_value(self.val_inst_size, xapian.sortable_serialise(instSize));
        if self.val_pkg_size != -1:
            document.add_value(self.val_pkg_size, xapian.sortable_serialise(pkgSize));

def init(info):
    """
    Create and return the plugin object.

    info is a dictionary with useful information.

    Currently it contains the following values:

    "values": a dict mapping index mnemonics to index numbers
    """
    return Sizes(info['values'])
