table.add_column("execSeq")
table.add_column("addedSeq")

table.add_column("actionTimeNs")
table.add_column("transactTimeNs")

table.add_column("action")
table.add_column("actionBy")
table.add_column("symbol")
table.add_column("side")
table.add_column("posSide")
table.add_column("ordType")
table.add_column("ordStatus")
table.add_column("execStatus")
table.add_column("curAssignedPosBalanceRv")

table.add_column("orderQty", style="green", justify="right")
table.add_column("execQty", style="green", justify="right")
table.add_column("cumQty", style="green", justify="right")
table.add_column("closedSize", style="green", justify="right")

table.add_column("tpPxRp", style="dim")
table.add_column("takeProfitRp", style="dim")
table.add_column("slPxRp", style="dim")
table.add_column("stopLossRp", style="dim")

table.add_column("execPriceRp", , style="green", justify="right")
table.add_column("stopPxRp", , style="green", justify="right")

table.add_column("feeRateRr", justify="right")
table.add_column("cumFeeRv", justify="right")
table.add_column("execValueRv", , style="dim", justify="right")
table.add_column("cumValueRv", , style="dim", justify="right")
table.add_column("closedPnlRv", justify="right")
table.add_column("curAccBalanceRv", justify="right")
-------------------------------------------------------------------------------------------------------
order.get("execSeq"),
order.get("addedSeq"),

order.get("actionTimeNs"),
order.get("transactTimeNs"),

order.get("action"),
order.get("actionBy"),
order.get("symbol"),
order.get("side"),
order.get("posSide"),
order.get("ordType"),
order.get("ordStatus"),
order.get("execStatus"),
order.get("curAssignedPosBalanceRv"),

order.get("orderQty"),
order.get("execQty"),
order.get("cumQty"),
order.get("closedSize"),

order.get("tpPxRp"),
order.get("takeProfitRp"),
order.get("slPxRp"),
order.get("stopLossRp"),

order.get("execPriceRp"),
order.get("stopPxRp"),

order.get("feeRateRr"),
order.get("cumFeeRv"),
order.get("execValueRv"),
order.get("cumValueRv"),
order.get("closedPnlRv"),
order.get("curAccBalanceRv"),