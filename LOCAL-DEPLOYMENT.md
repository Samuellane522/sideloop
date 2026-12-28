# Local deployment

The `samuel/local-deployment` branch carries the phone-number Apple Account form support and a local-only web dashboard with narrowly scoped USB device access. The upstream source remains `filippofinke/sideloop`.

## Update safely

1. Wait for any active signing job to finish.
2. Run `git switch samuel/local-deployment && git fetch upstream && git merge upstream/main`.
3. Resolve any merge conflicts before deploying. Run `python3 -m unittest discover -s tests -v`.
4. Run `docker compose up -d --build` and check `curl -fsS http://127.0.0.1:8080/api/health`.
5. Push the updated branch to your fork (`git push`).

Do not overwrite `.env` or `data/` when updating; they are ignored and hold configuration, app files, pairing data and sensitive credentials. Keep them private and back them up locally. The dashboard is bound to localhost; use it on the Linux desktop.
