// JavaScript client (Node 18+ / browsers) for the Porn API on RapidAPI.
// Free key: https://rapidapi.com/Pornalizer/api/porn-api8
const HOST = 'porn-api8.p.rapidapi.com';

export class PornAPI {
  constructor(key, host = HOST) { this.key = key; this.host = host; }

  async #get(path, params = {}) {
    const q = new URLSearchParams(Object.entries(params).filter(([, v]) => v !== undefined && v !== null)
      .map(([k, v]) => [k, Array.isArray(v) ? v.join(',') : String(v)]));
    const res = await fetch(`https://${this.host}/${path}${q.size ? '?' + q : ''}`, {
      headers: { 'X-RapidAPI-Key': this.key, 'X-RapidAPI-Host': this.host },
    });
    const body = await res.json().catch(() => ({}));
    if (!res.ok) {
      const err = new Error(`${res.status}: ${body.error?.message ?? res.statusText}`);
      err.status = res.status; err.param = body.error?.param; throw err;
    }
    return body;
  }

  search(filters = {}) { return this.#get('search', filters); }
  video(id) { return this.#get(`videos/${Number(id)}`); }
  related(id, limit) { return this.#get(`videos/${Number(id)}/related`, { limit }); }
  random(count, filters = {}) { return this.#get('videos/random', { count, ...filters }); }
  list(kind, opts = {}) { return this.#get(kind, opts); }   // tags | categories | performers | studios
}
