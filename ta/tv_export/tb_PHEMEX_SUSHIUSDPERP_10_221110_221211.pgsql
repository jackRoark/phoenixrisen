select  index          ,"5"             ,"upper 10"     ,"EMA-pick source" ,"ma fan bull"                                      
,"time"                ,"9"             ,"upper 8"      ,"5.1"             ,"ma fan bear"                
,open                  ,"13"            ,"upper 6"      ,"9.1"             ,"ma fan both"                
,high                  ,"ParabolicSAR"  ,"upper 5"      ,"13.1"            ,"maFanBull_spread"                
,low                   ,"100"           ,"upper 4"      ,"21"              ,"maFanBear_spread"                
,close                 ,"150"           ,"upper 3"      ,"50"              ,crossover5_55                
,"EMA"                 ,"200"           ,"upper 2"      ,"55.1"            ,crossunder5_55                
,"Smoothing Line"                       ,"upper 1.5"    ,"100.1"           ,crossover13_55                
,"EMA.1"                                ,"upper 1"      ,"150.1"           ,crossunder13_55                
,"Smoothing Line.1"                     ,"lower 1"      ,"200.1"           ,"historical55.1"                
,"55"                                   ,"lower 1.5"    ,"350"             ,cross55_o_historical                
,historical55                           ,"lower 2"      ,"700"             ,cross55_u_historical                
,"historicalPlus"                       ,"lower 3"      ,"1600"            ,"historicalPlus.1"                
,"historicalMinus"                      ,"lower 4"                         ,"historicalMinus.1"                                                      
                                        ,"lower 5"                         ,cross55_o_plus                
                                        ,"lower 6"                         ,cross55_u_minus                
                                        ,"lower 10"                        ,"current55_GT_historicalPlus"                                                                                                                       
                                                                           ,"current55_LT_historicalMinus"            
                                                                           ,"bigFan_L"            
                                                                           ,"bigFan_S"            
                                                                           ,"all3L"                                                                                                                             
                                                                           ,"all3S"                                                                                                                                                            
from public."tb_PHEMEX_SUSHIUSDPERP_10_221110_221211"
LIMIT 1000