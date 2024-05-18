# common to all 3 --------------------------------------------------------------
# do not keep pending if it stalled after 5 crossed 200 and never made it past 
# 26 no more than two bars (21 min)

ordersCreating\aroonV3_followUp\conditionalPositions_loopCheck.py






    # zeroLoss ---------------------------------------------------------------------
    # set the sl to the entry price (or just above) asap and only count on price
    # action that is trending/breaking upward and won't be pulling back below the 
    # entry. 
    #       try with tp
    #       try with ts
    #       try with both? --> no










    # trailingStop -----------------------------------------------------------------
    # immediately set a peg-only TS
    # continuously update the TS peg













    # simply -----------------------------------------------------------------------
    # 3:1 (from high/low)
    # 	• tp=3
    # 	• sl=1
    # let it ride