//@version=5
indicator("highest", overlay = true)
barsBack = 150
highestLately = high > ta.highest(high[1], barsBack)
lowestLately  = low  < ta.lowest(  low[1], barsBack)

plotchar(highestLately, "highest", "H", location.abovebar , color.fuchsia, 0, ".", color.yellow, true, show_last = 1000, size=size.tiny, display=display.all)
plotchar(lowestLately , "highest", "L", location.belowbar , color.fuchsia, 0, "|", color.white, true, show_last = 1000, size=size.tiny, display=display.all)