import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    // 前端 /api/* 代理到本地 FastAPI（server/，:8000）
    proxy: {
      '/api': 'http://localhost:8000',
    },
  },
})
