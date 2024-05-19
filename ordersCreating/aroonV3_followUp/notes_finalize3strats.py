# common to all 3 --------------------------------------------------------------
# do not keep pending if it stalled after 5 crossed 200 and never made it past 
# 26 no more than two bars (21 min)

ordersCreating\aroonV3_followUp\conditionalPositions_loopCheck.py



# zeroLoss -------------------------------------------------------------------------------------------------------------
# set the sl to the entry price (or just above) asap and only count on price
# action that is trending/breaking upward and won't be pulling back below the 
# entry. 
#       try with tp
#       try with ts
#       try with both? --> no

if LONG:
    # set sl=0 asap, if not already -----------------------------------------------------------------
    if (mark > entry 
        and 
        sl   < entry):

        # set it
        set sl = 0


    # already been set--------------------------------------------------------------
    elif (#mark > entry  # redundant
        #and             # redundant
        sl   > entry):

        do nothing


    # keep wait if still young------------------------------------------------------
    elif (#mark < entry    # redundant
        #and               # redundant
        sl   < entry
        and
        age < 21):

        do nothing--keep waiting


    else:

        delete



elif SHORT:



else
    error








# trailingStop -----------------------------------------------------------------
# immediately set a peg-only TS
# continuously update the TS peg











# simply -----------------------------------------------------------------------
# 3:1 (from high/low)
# 	• tp=3
# 	• sl=1
# let it ride