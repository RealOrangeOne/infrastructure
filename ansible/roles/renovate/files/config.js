module.exports = {
  endpoint: 'https://git.theorangeone.net/',
  token: '{{ vault_renovate_gitea_token }}',
  platform: 'gitea',
  //dryRun: true,
  autodiscover: true,
  onboarding: false,
  redisUrl: 'redis://redis',
  repositoryCache: 'enabled',
  persistRepoData: true,
  baseDir: "/mnt/data",
  cacheDir: "/mnt/data/cache"
};
