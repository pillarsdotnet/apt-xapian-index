class Template:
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
        return 0

    def init(self, progress):
        """
        If needed, perform long initialisation tasks here.

        The progress indicator can be used to report progress.
        """
        pass

    def doc(self):
        """
        Return documentation information for this data source.

        The documentation information is a dictionary with these keys:
          name: the name for this data source
          shortDesc: a short description
          fullDoc: the full description as a chapter in ReST format
        """
        #return dict(
        #    name = "template",
        #    shortDesc = "Example plugin that does nothing",
        #    fullDoc = """
        #    Here goes full documentation in ReST format
        #    """
        #)

        # Return None if you don't want this file to appear in the
        # documentation.  Probably, only the Template plugin should do that.
        return None

    def index(self, document, pkg):
        """
        Update the document with the information from this data source.

        document  is the document to update
        pkg       is the python-apt Package object for this package
        """
        pass

def init(info):
    """
    Create and return the plugin object.

    info is a dictionary with useful information.

    Currently it contains the following values:

    "values": a dict mapping index mnemonics to index numbers
    """
    return Template()
