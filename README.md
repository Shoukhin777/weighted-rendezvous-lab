# weighted-rendezvous-lab

Created and owned by Shoukhin.

Deterministic weighted rendezvous placement and remapping analysis for synthetic workload keys.

## Usage (Python 3.10+)

```sh
python tool.py placement.json
python -m unittest -v
```

Example JSON input:

```json
{
  "nodes": [
    {
      "id": "worker-a",
      "weight": 1
    },
    {
      "id": "worker-b",
      "weight": 2
    }
  ],
  "keys": [
    "sample-1",
    "sample-2"
  ],
  "remove": [
    "worker-b"
  ]
}
```

Uses SHA-256, length-prefixed UTF-8 identifiers and an exponential-race score, -log(U)/weight. A 52-bit midpoint uniform sample avoids zero and one. Lowest score wins; IDs break ties. Positive integer weights describe relative selection probabilities, not guaranteed capacities or security boundaries. Removing a member changes only keys previously assigned to that member; adding members can move keys to the new member. Floating-point implementations can differ at extremely close scores. No workload dispatch, service discovery or actual keys are transmitted. Use synthetic names.

## License
MIT. See LICENSE.
