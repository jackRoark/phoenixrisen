import asyncio
import json
import time
import hmac
import hashlib
import websockets
from rich.live import Live
from rich.table import Table
from rich.console import Console

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import fn_epochIso

API_KEY = "31ab9955-959d-432a-a9e0-2b11f08a924b"
API_SECRET = "_6j015KLO0kHb2c3rY--RF7VfV1uUG68UjkbmDXnfckwMTM4MWQ4MC0yZDNkLTQ1MTAtOTY4MC1iN2RmOGY1Mjg1MGE"
URI = "wss://ws.phemex.com"

def sign(expiry: int) -> str:
    msg = f"{API_KEY}{expiry}"
    return hmac.new(
        API_SECRET.encode(),
        msg.encode(),
        hashlib.sha256
    ).hexdigest()

console = Console()

def generate_table(orders_data) -> Table:
    """Creates a new Table object from the current data state."""
    
    title_ =  (f'''Phemex Private Order Stream -- ordersCreating\manual\localWebsockets\websocket_entryCurrentLive.py
                ¹ - capbRv¹ (curAssignedPosBalanceRv)
                ² - priceRp² -- for limit trigger; when market, this is garbage
                ³ - cabRv³ (curAccBalanceRv) -- Balance (without Unrealized PNL; iow: Total Equity - Unrealized PNL)''')

    table = Table(title=title_, 
                  style="bold cyan", 
                  show_footer=True)
    
    # table.add_column("execSeq")
    # table.add_column("addedSeq")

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
    table.add_column("capbRv¹", justify="right") # *curAssignedPosBalanceRv

    table.add_column("orderQty", style="green", justify="right")
    table.add_column("execQty", style="green", justify="right")
    table.add_column("closedSize", style="green", justify="right")
    table.add_column("cumQty", style="green", justify="right")

    # table.add_column("tpPxRp", style="dim")
    table.add_column("takeProfitRp", style="dim")
    # table.add_column("slPxRp", style="dim")
    table.add_column("stopLossRp", style="dim")

    table.add_column("stopPxRp", style="green", justify="right")
    table.add_column("priceRp²", style="green", justify="right") # priceRp² -- for limit trigger; when market, this is garbage
    table.add_column("execPriceRp", style="green", justify="right")

    table.add_column("feeRateRr", justify="right")
    table.add_column("execFeeRv", style="red", justify="right")
    table.add_column("cumFeeRv", style="red", justify="right")
    table.add_column("execValueRv", style="dim", justify="right")
    table.add_column("cumValueRv", style="dim", justify="right")
    table.add_column("closedPnlRv", justify="right")
    table.add_column("cabRv³", justify="right") # cabRv³ (curAccBalanceRv) -- Balance (without Unrealized PNL; iow: Total Equity - Unrealized PNL)

    for order in orders_data:
        # Custom logic: color rows based on action type
        row_style = "bold green" if order[1] == "New" else "white"
        # table.add_row(*[str(item) for item in order], style=row_style)
        table.add_row(*[str(item) for item in order])
    
    return table

async def private_ws():
    # Initialize the Live display
    # screen=True makes it look like a dashboard that clears when you exit
    with Live(generate_table([]), refresh_per_second=4, screen=True) as live:
        async with websockets.connect(URI) as ws:
            expiry = int(time.time()) + 60
            auth_msg = {
                "method": "user.auth",
                "params": ["API", API_KEY, sign(expiry), expiry],
                "id": 111
            }
            await ws.send(json.dumps(auth_msg))

            sub_msg = {"method": "aop_p.subscribe", "params": [], "id": 222}
            await ws.send(json.dumps(sub_msg))

            while True:
                raw = await ws.recv()
                msg = json.loads(raw)

                if 'orders_p' in msg:
                    processed_rows = [] # for rich
                    
                    for order in msg["orders_p"]:
                        # for tp1/2=====================================================================================
                        # 1. Grab the value you need
                        symbol_      = order.get("symbol")
                        side_        = order.get("side")
                        ordStatus_   = order.get("ordStatus")
                        execQty_     = order.get("execQty")
                        execPriceRp_ = order.get("execPriceRp")
                        addTPs       = ordStatus_ == "Filled"
                        if ordStatus_ == "Filled":
                            # 2. Pass it to your other function immediately
                            fn_addTPs(symbol_,side_,ordStatus_,execQty_,execPriceRp_)
                            # print(f'''
                            #     symbol_     {symbol_     }
                            #     side_       {side_       }
                            #     posSide_    {posSide_    }
                            #     ordStatus_  {ordStatus_  }
                            #     execQty_    {execQty_    }
                            #     execPriceRp_{execPriceRp_}
                            #     ''')
                            pass

                        # for RICH only: Process the data just like before==============================================
                        forTPadd_symbol      = f"[yellow]{symbol_     }[/]" if addTPs else symbol_     
                        forTPadd_side        = f"[yellow]{side_       }[/]" if addTPs else side_       
                        forTPadd_ordStatus   = f"[yellow]{ordStatus_  }[/]" if addTPs else ordStatus_  
                        forTPadd_execQty     = f"[yellow]{execQty_    }[/]" if addTPs else execQty_    
                        forTPadd_execPriceRp = f"[yellow]{execPriceRp_}[/]" if addTPs else execPriceRp_
                        processed_rows.append([
                            # order.get("execSeq"),
                            # order.get("addedSeq"),

                            str(fn_epochIso(order.get("actionTimeNs")))[2:26:1], 
                            str(fn_epochIso(order.get("transactTimeNs")))[2:26:1], 

                            order.get("action"),
                            order.get("actionBy"),
                            # order.get("symbol"),
                            forTPadd_symbol,
                            # order.get("side"),
                            forTPadd_side,
                            order.get("posSide"),
                            order.get("ordType"),
                            # order.get("ordStatus"),
                            forTPadd_ordStatus,
                            order.get("execStatus"),
                            f"{float(order.get('curAssignedPosBalanceRv')):.2f}",

                            order.get("orderQty"),
                            # order.get("execQty"),
                            forTPadd_execQty,
                            order.get("closedSize"),
                            order.get("cumQty"),

                            # order.get("tpPxRp"),
                            order.get("takeProfitRp"),
                            # order.get("slPxRp"),
                            order.get("stopLossRp"),

                            order.get("stopPxRp"),
                            order.get("priceRp"),
                            # order.get("execPriceRp"),
                            forTPadd_execPriceRp,

                            order.get("feeRateRr"),
                            f"{float(order.get('execFeeRv')):.2f}",
                            f"{float(order.get('cumFeeRv')):.2f}",
                            f"{float(order.get('execValueRv')):.2f}",
                            f"{float(order.get('cumValueRv')):.2f}",
                            f"{float(order.get('closedPnlRv')):.2f}",
                            f"{float(order.get('curAccBalanceRv')):.2f}"
                        ])
                        
                    # Instead of printing, we update the Live object
                    live.update(generate_table(processed_rows))

asyncio.run(private_ws())