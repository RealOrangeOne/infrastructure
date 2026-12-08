module.exports = {
  endpoint: 'https://git.theorangeone.net/',
  token: '{{ vault_renovate_gitea_token }}',
  platform: 'forgejo',
  //dryRun: true,
  autodiscover: true,
  onboarding: false,
  redisUrl: 'redis://redis',
  repositoryCache: 'enabled',
  persistRepoData: true,
  baseDir: "/mnt/data",
  cacheDir: "/mnt/data/cache",
  hostRules: [
    {
      abortOnError: true,
      concurrentRequestLimit: 1,
      maxRetryAfter: 120,
      enableHttp2: true
    },
    {
      matchHost: "lscr.io",
      maxRequestsPerSecond: 0.25,  // lscr has a strange rate limit
    }
  ]
};
