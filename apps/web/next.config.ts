// import type { NextConfig } from "next";

// const nextConfig: NextConfig = {
//   output: "standalone",
// };

// export default nextConfig;



import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  async rewrites() {
    return [
      {
        source: "/screenshots/:path*",
        destination: "http://127.0.0.1:8000/screenshots/:path*",
      },
    ];
  },
};

export default nextConfig;