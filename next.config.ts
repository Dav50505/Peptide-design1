import type { NextConfig } from "next";
import path from "path";

const nextConfig: NextConfig = {
  outputFileTracingRoot: path.resolve(__dirname),
  outputFileTracingIncludes: {
    "/*": ["./data.db", "./data.db-shm", "./data.db-wal"],
  },
  // Allow importing from shared/ with @shared alias
  webpack: (config) => {
    config.resolve.alias = {
      ...config.resolve.alias,
      "@shared": require("path").resolve(__dirname, "shared"),
    };
    return config;
  },
};

export default nextConfig;
