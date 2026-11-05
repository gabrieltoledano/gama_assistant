import sys
sys.stdout.reconfigure(encoding='utf-8')
import generate_rapa_october_slides as g

requests = g.requests
chunk_size = 50
print(f"Total requests: {len(requests)}")

for chunk_idx in range((len(requests)-1)//chunk_size + 1):
    c = requests[chunk_idx*chunk_size : (chunk_idx+1)*chunk_size]
    for req_idx, req in enumerate(c):
        global_idx = chunk_idx * chunk_size + req_idx
        if 'createImage' in req:
            ci = req['createImage']
            print(f"Chunk {chunk_idx+1}, idx {req_idx} (global {global_idx}): {ci['objectId']} -> {ci['url']}")
