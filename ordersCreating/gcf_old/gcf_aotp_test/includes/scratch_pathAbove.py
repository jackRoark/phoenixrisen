from pathlib import Path

print('Path(__file__)::::::::::::::::::::::::::::::::::', Path(__file__))
print('Path(__file__).resolve()::::::::::::::::::::::::', Path(__file__).resolve())
print('Path(__file__).resolve().parent:::::::::::::::::', Path(__file__).resolve().parent)
print('Path(__file__).resolve().parent.parent.:::::::::', Path(__file__).resolve().parent.parent)
print('Path(__file__).resolve().parent.parent.parent:::', Path(__file__).resolve().parent.parent.parent)
print('Path(__file__).resolve().parents[0]:::::::::::::', Path(__file__).resolve().parents[0])
print('Path(__file__).resolve().parents[1]:::::::::::::', Path(__file__).resolve().parents[1])
print('Path(__file__).resolve().parents[2]:::::::::::::', Path(__file__).resolve().parents[2])
# sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask')) #sql includes

script_dir_parent           = Path(__file__).resolve().parent
script_dir_grandparent      = Path(__file__).resolve().parent.parent
script_dir_greatGrandparent = Path(__file__).resolve().parent.parent.parent
file_path = script_dir_parent / 'action.py'
file_path2 = script_dir_grandparent / 'reason.py'
print('file_path1', file_path)
print('file_path2', file_path2)



# from https://www.tutorialspoint.com/How-to-open-a-file-in-the-same-directory-as-a-Python-script#:~:text=getcwd()%20to%20Get%20the,same%20directory%20as%20the%20script.
def open_file_safely(file_name):
   try:
      script_dir = Path(__file__).resolve().parent
      file_path = script_dir / file_name

      with open(file_path, 'r') as file:
         content = file.read()

      return content
   except FileNotFoundError:
      print(f"The file '{file_name}' was not found in the same directory as the script.")
      return None

# see ordersCreating\elephant\scratch_update.py
# and ordersCreating\gcf_aotp_test\fns_misc.py
   
# # an example of accessing functions in fns_misc.py which is located in  
# # \ordersCreating\gcf_aroonHTFs\
# # from a template in 
# # \ordersCreating\gcf_aroonHTFs_forLocal\
# from pathlib import Path
# import sys
# sys.path.append(str(Path(__file__).resolve().parents[1] / 'gcf_aroonHTFs')) #sql includes
# from fns_ccxt import *
