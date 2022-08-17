import glob

mypath = "D:/_/gitRepos/phoenixRisen/"

for thisFile in glob.glob("D:/_/gitRepos/phoenixRisen/*"):
    # print(thisFile)
    pass

from os import listdir
from os.path import isfile, join

for dir in listdir(mypath):
    print(dir)
for f in listdir(mypath):
    print(f)

# onlyfiles = [f  if isfile(join(mypath, f))]    

# for aFile in onlyfiles:
#     print(aFile)
SO:3207219