## create collection
## ingest data
## split it into chunks ,
##    - keep a separate function to allow different chunking for md separately
## create ids, attach metadata to chunks
## save the data


# daemon will send it  (texcontent(fromfile),metadata,mdfile:yes or no):
#
# we will first check size of textcontent , its a lot bigger ->
# chunk it using recursive or md aware chunking
# attach metadata to each chunks (same metadata ) -metadata
# (source,
# filetype,
# filename,
# date)
# then create ids for them
# then save it
