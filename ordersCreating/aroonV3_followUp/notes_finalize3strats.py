# common to all 3 --------------------------------------------------------------
# do not keep pending if it stalled after 5 crossed 200 and never made it past 
# 26 no more than two bars (21 min)
#   ordersCreating\aroonV3_followUp\conditionalPositions_loopCheck.py

# 3 strats: zeroLoss, trailingStop, simple


#region: zeroLoss ======================================================================================================
# set the sl to the entry price (or just above) asap and only count on price
# action that is trending/breaking upward and won't be pulling back below the 
# entry. 
#       try with tp
#       try with ts
#       try with both? --> no
LONG = True
SHORT = True
mark  = 5555
entry = 3333
slOld = 1111
slNew = 4444
message = 'nuthing yet'
age = 8

if LONG:
    # set sl=0 asap, if not already --------------------------------------------
    if (mark > entry 
        and 
        slOld   < entry):

        # set it
        message = f'1::sl was {slOld} and now it\'s {slNew}'


    # had already been set------------------------------------------------------
    elif (#mark > entry  # redundant
        #and             # redundant
        slOld   > entry):

        message = '2::do nothing from now on'


    # keep wait if still young--------------------------------------------------
    elif (#mark < entry    # redundant
        #and               # redundant
        # slOld   < entry  # redundant
        # and              # redundant
        age < 21):

        message = (f'3::do nothing--keep waiting for it to pass entry or get ' 
                   f'too old (or set TS with only 1 atr to raise sl asap)\n'
                   f'but then how is tha tdifferent from #4 "delete via TS"??')

    # delete--too old-----------------------------------------------------------
    else:

        message = '4::delete--too old'

elif SHORT:
    pass
else:
    message = '5::error'
print(message)
#endregion







#region: trailingStop ===================================================================================================
# immediately set a peg-only TS
# continuously update the TS peg
#endregion




#region: simple ========================================================================================================
# 3:1 (from high/low)
# 	• tp=3
# 	• sl=1
# let it ride
#endregion