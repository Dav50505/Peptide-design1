import type { NextConfig } from "next";

const nextConfig: NextConfig = {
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
