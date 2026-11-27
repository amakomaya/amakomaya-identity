import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Relative base so the built site works from any folder or static host (GitHub Pages, S3, intranet).
export default defineConfig({
  base: "./",
  plugins: [react()],
  build: { outDir: "dist", chunkSizeWarningLimit: 900 },
});
