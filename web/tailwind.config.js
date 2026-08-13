/** @type {import('tailwindcss').Config} */
// Meshy 品牌 token（取自 brand/meshy_visual_system.md §5.1）。
// 80/15/5 克制律：80% 深色 + 15% 白字 + 5% 荧光绿。绿色仅作强调，绝不大面积铺。
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: {
          DEFAULT: "#0a0a0a", // 主背景
          card: "#151515",    // 卡片背景
          ui: "#1e1e1e",      // UI 元素背景
          line: "#2a2a2a",    // 描边/分割线
        },
        fg: {
          DEFAULT: "#ffffff", // 主文字
          dim: "#a0a0a0",     // 副文字
          mute: "#737373",    // 辅助信息
        },
        lime: {
          DEFAULT: "#c8ff00", // 强调（荧光绿）
          alt: "#39ff14",     // 备用荧光绿
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '"PingFang SC"', '"Hiragino Sans GB"', '"Microsoft YaHei"', 'sans-serif'],
        mono: ['"SF Mono"', 'ui-monospace', '"JetBrains Mono"', 'monospace'],
      },
      boxShadow: {
        glow: "0 0 44px rgba(200,255,0,0.25)",
        "glow-sm": "0 0 16px rgba(200,255,0,0.18)",
      },
      keyframes: {
        rise: {
          "0%": { opacity: "0", transform: "translateY(12px)" },
          "100%": { opacity: "1", transform: "translateY(0)" },
        },
        "pulse-glow": {
          "0%,100%": { boxShadow: "0 0 0 0 rgba(200,255,0,0.0)" },
          "50%": { boxShadow: "0 0 18px 2px rgba(200,255,0,0.35)" },
        },
        blink: {
          "0%,100%": { opacity: "0.25" },
          "50%": { opacity: "1" },
        },
      },
      animation: {
        rise: "rise 0.45s cubic-bezier(0.22,1,0.36,1) both",
        "pulse-glow": "pulse-glow 1.4s ease-in-out infinite",
        blink: "blink 1.1s ease-in-out infinite",
      },
    },
  },
  plugins: [],
};
