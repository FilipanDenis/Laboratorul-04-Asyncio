# server.py — detecție online a anomaliilor, cu asyncio
import asyncio, json, time
import numpy as np

REF, K, PRAG_MIN = 10, 5, 0.5

class Detector:
    """Predicție liniară din ultimele 2 valori normale; anomalie dacă
    reziduul depășește max(K·σ_ref, PRAG_MIN)."""
    def __init__(self):
        self.ref, self.prag = [], None

    def verifica(self, v):
        if self.prag is None:                       # faza de referință
            self.ref.append(v)
            if len(self.ref) == REF:
                r = np.diff(self.ref, 2)            # reziduuri de referință
                self.prag = max(K * np.std(r), PRAG_MIN)
                self.a, self.b = self.ref[-2], self.ref[-1]
            return False
        if abs(v - (2 * self.b - self.a)) > self.prag:
            return True                             # nu intră în istoric
        self.a, self.b = self.b, v
        return False

async def handle_client(reader, writer):
    addr = writer.get_extra_info("peername")
    print("Conexiune de la", addr)
    det, n = Detector(), 0
    while line := await reader.readline():
        m = json.loads(line); n += 1
        if det.verifica(m["value"]):
            t = time.strftime("%H:%M:%S", time.localtime(m["time"]))
            print(f"ANOMALIE #{m['i']} la {t}: {m['value']:.3f}")
    print(f"{addr}: {n} valori primite, conexiune închisă")
    writer.close()
    await writer.wait_closed()

async def main():
    server = await asyncio.start_server(handle_client, "127.0.0.1", 65432)
    print("Serverul așteaptă conexiuni...")
    async with server:
        await server.serve_forever()

asyncio.run(main())
