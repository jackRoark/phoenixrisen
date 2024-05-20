# common to all 3 --------------------------------------------------------------
# do not keep pending if it stalled after 5 crossed 200 and never made it past 
# 26 no more than two bars (21 min)

# ordersCreating\aroonV3_followUp\conditionalPositions_loopCheck.py



# zeroLoss -------------------------------------------------------------------------------------------------------------
# set the sl to the entry price (or just above) asap and only count on price
# action that is trending/breaking upward and won't be pulling back below the 
# entry. 
#       try with tp
#       try with ts
#       try with both? --> no
LONG = True
SHORT = True
mark  = 2222
entry = 3333
slOld = 1111
slNew = 4444
message = 'nuthing yet'
age = 24

if LONG:
    # set sl=0 asap, if not already -----------------------------------------------------------------
    if (mark > entry 
        and 
        slOld   < entry):

        # set it
        slNew = 4444
        message = f'1::sl was {slOld} and now it\'s {slNew}'


    # had already been set--------------------------------------------------------------
    elif (#mark > entry  # redundant
        #and             # redundant
        slOld   > entry):

        message = '2::do nothing from now on'


    # keep wait if still young------------------------------------------------------
    elif (#mark < entry    # redundant
        #and               # redundant
        # slOld   < entry  # redundant
        # and              # redundant
        age < 21):

        message = '3::do nothing--keep waiting for it to pass entry or get too old (or set TS)'


    else:

        message = '4::delete--too old'

elif SHORT:
    pass
else:
    message = '5::error'
print(message)







# trailingStop -----------------------------------------------------------------
# immediately set a peg-only TS
# continuously update the TS peg











# simply -----------------------------------------------------------------------
# 3:1 (from high/low)
# 	• tp=3
# 	• sl=1
# let it ride