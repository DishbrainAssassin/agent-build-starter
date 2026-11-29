export function status(lastSuccess, now, maxAge) {
  if (![lastSuccess, now, maxAge].every(Number.isFinite) || maxAge < 0 || lastSuccess > now) return "unknown";
  return now - lastSuccess <= maxAge ? "fresh" : "stale";
}
