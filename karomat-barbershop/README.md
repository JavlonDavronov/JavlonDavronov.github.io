# Karomat Barbershop
Public GitHub Pages: four-view, browser-local hairstyle sketch demo. No photo leaves the browser in sketch mode.
Private AI prototype: Node 22+ server, no dependencies. Serve the same index.html via server.mjs.
- An authorized account administrator must configure OPENAI_API_KEY as a runtime environment secret (never put it in source, client JavaScript or GitHub).
- Start server.mjs with Node; open the localhost URL printed in the terminal.
- Select a hairstyle, add four photos and obtain specific permission before submitting to the OpenAI image-edit service.
- The API can incur usage charges; the server is intentionally local-only and limits requests to one at a time. Do not expose it publicly without authentication, quotas, HTTPS and a privacy review.
- GitHub Pages serves static files and cannot run this Node server. The live demo therefore reports AI server unavailable.
- Generated appearance is a visual preview, not a recommendation based on physical features or a guarantee of the salon result.
- Local server/status and syntax checked; live image generation requires an authorized API credential and is not yet verified.
