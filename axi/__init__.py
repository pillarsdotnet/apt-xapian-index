import os

# Setup configuration
PLUGINDIR = os.environ.get("AXI_PLUGIN_DIR", "/usr/share/apt-xapian-index/plugins")
XAPIANDBPATH = os.environ.get("AXI_DB_PATH", "/var/lib/apt-xapian-index")
XAPIANDBSTAMP = XAPIANDBPATH + "/update-timestamp"
XAPIANDBLOCK = XAPIANDBPATH + "/update-lock"
XAPIANDBUPDATESOCK = XAPIANDBPATH + "/update-socket"
XAPIANDBVALUES = XAPIANDBPATH + "/values"
XAPIANDBDOC = XAPIANDBPATH + "/README"


