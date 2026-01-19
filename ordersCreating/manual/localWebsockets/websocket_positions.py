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
    table = Table(title="Phemex Private Position Stream - ordersCreating\manual\localWebsockets\websocket_positions.py", style="bold cyan")
    
    table.add_column("createdAtNs")   
    table.add_column("transactTimeNs")  
    table.add_column("symbol")   
    
    table.add_column("side", style="blue")   
    table.add_column("posSide", style="blue")   
    table.add_column("size")   
    
    table.add_column("markPriceRp", style="green", justify="right")   
    table.add_column("avgEntryPriceRp", style="green", justify="right")   
    
    table.add_column("positionStatus")   
    table.add_column("crossSharedBalanceRv")   
    
    table.add_column("cumFundingFeeRv", style="red", justify="right")   
    table.add_column("cumTransactFeeRv", style="red", justify="right")   
    table.add_column("curTermRealisedPnlRv")   
    table.add_column("cumClosedPnlRv")   
    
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
                    # Process the data just like before
                    processed_rows = []
                    for order in msg["orders_p"]:
                        processed_rows.append([
                            str(fn_epochIso(order.get("createdAtNs")))[2:26:1] if order.get("createdAtNs") else order.get("createdAtNs"),
                            str(fn_epochIso(order.get("transactTimeNs")))[2:26:1] if order.get("transactTimeNs") else order.get("transactTimeNs"),
                            order.get("symbol"),              

                            order.get("side"),                
                            order.get("posSide"),             
                            order.get("size"),     

                            f"{float(order.get('markPriceRp')):.2f}" if order.get('markPriceRp') else order.get('markPriceRp'),
                            f"{float(order.get('avgEntryPriceRp')):.2f}" if order.get('avgEntryPriceRp') else order.get('avgEntryPriceRp'),

                            order.get('positionStatus'),  
                                
                            f"{float(order.get('crossSharedBalanceRv')):.2f}" if order.get('crossSharedBalanceRv') else order.get('crossSharedBalanceRv'),

                            f"{float(order.get('cumFundingFeeRv')):.2f}" if order.get('cumFundingFeeRv') else order.get('cumFundingFeeRv'),
                            f"{float(order.get('cumTransactFeeRv')):.2f}" if order.get('cumTransactFeeRv') else order.get('cumTransactFeeRv'),
                            f"{float(order.get('curTermRealisedPnlRv')):.2f}" if order.get('curTermRealisedPnlRv') else order.get('curTermRealisedPnlRv'),
                            f"{float(order.get('cumClosedPnlRv')):.2f}" if order.get('cumClosedPnlRv') else order.get('cumClosedPnlRv'),
                        ])
                    
                    # Instead of printing, we update the Live object
                    live.update(generate_table(processed_rows))

asyncio.run(private_ws())