class TimeLimitedCache {
    constructor() {
        this.data = new Map();
    }
    set(key, value, duration) {
        const now = Date.now();
        const old = this.data.get(key);
        this.data.set(key, {value, expires: now + duration});
        return !!old && old.expires > now;
    }
    get(key) {
        const item = this.data.get(key);
        return item && item.expires > Date.now() ? item.value : -1;
    }
    count() {
        const now = Date.now();
        for (const [key, item] of this.data) {
            if (item.expires <= now) this.data.delete(key);
        }
        return this.data.size;
    }
}
