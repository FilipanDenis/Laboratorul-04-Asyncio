# client.py — trimite câte o valoare la 10 ms, un mesaj JSON pe linie
import asyncio, json, time

async def client(fisier="data.txt", host="127.0.0.1", port=65432):
    valori = [float(l) for l in open(fisier)]
    reader, writer = await asyncio.open_connection(host, port)
    for i, v in enumerate(valori):
        msg = {"i": i, "time": time.time(), "value": v}
        writer.write(json.dumps(msg).encode() + b"\n")  # framing
        await writer.drain()
        await asyncio.sleep(0.01)
    writer.close()
    await writer.wait_closed()

asyncio.run(client())
