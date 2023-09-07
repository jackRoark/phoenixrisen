from pathlib import Path

print('Path(__file__)::::::::::::::::::::::::::::::::::::::::', Path(__file__))
print('Path(__file__).resolve()::::::::::::::::::::::::::::::', Path(__file__).resolve())
print('Path(__file__).resolve().parent:::::::::::::::::::::::', Path(__file__).resolve().parent)
print('Path(__file__).resolve().parent.parent.:::::::::::::::', Path(__file__).resolve().parent.parent)
print('Path(__file__).resolve().parent.parent.parent:::::::::', Path(__file__).resolve().parent.parent.parent)
print('Path(__file__).resolve().parent.parent.parent.parent::', Path(__file__).resolve().parent.parent.parent.parent)

script_dir_parent           = Path(__file__).resolve().parent
script_dir_grandparent      = Path(__file__).resolve().parent.parent
script_dir_greatGrandparent = Path(__file__).resolve().parent.parent.parent
script_dir_g2Grandparent    = Path(__file__).resolve().parent.parent.parent.parent
parent           = script_dir_parent / 'action.py'
grandparent      = script_dir_grandparent / 'reason.py'
greatGrandparent = script_dir_greatGrandparent / 'I.py'
g2Grandparent    = script_dir_g2Grandparent / 'virtue.py'
print('parent          ', parent          )
print('grandparent     ', grandparent     )
print('greatGrandparent', greatGrandparent)
print('g2Grandparent'   , g2Grandparent)