// Meshy 友好小机器人 mark（呼应品牌活泼吉祥物）。荧光绿头 + 深色眼，固定配色。
export function RobotMark({ className = "h-6 w-6" }: { className?: string }) {
  return (
    <svg viewBox="0 0 32 32" fill="none" className={className} aria-hidden="true">
      <rect x="6" y="9" width="20" height="16" rx="6" fill="#c8ff00" />
      <rect x="15" y="3.5" width="2" height="4.5" rx="1" fill="#c8ff00" />
      <circle cx="16" cy="4" r="2" fill="#c8ff00" />
      <circle cx="12.5" cy="17" r="2.4" fill="#0a0a0a" />
      <circle cx="19.5" cy="17" r="2.4" fill="#0a0a0a" />
      <rect x="12" y="21.5" width="8" height="1.8" rx="0.9" fill="#0a0a0a" opacity="0.55" />
    </svg>
  );
}

// 圆形头像：深底 + 荧光绿机器人，用作各平台「Meshy」账号头像。
export function RobotAvatar({ className = "h-10 w-10" }: { className?: string }) {
  return (
    <span className={`inline-flex items-center justify-center rounded-full bg-ink ring-1 ring-ink-line ${className}`}>
      <RobotMark className="h-[62%] w-[62%]" />
    </span>
  );
}
