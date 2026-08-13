import type { ResultSet } from "../data/types";

// 把素材发给后端生成四平台文案。失败时抛出带后端 detail 的错误。
export async function generate(file: File, context: string): Promise<ResultSet> {
  const fd = new FormData();
  fd.append("file", file);
  fd.append("context", context ?? "");
  const res = await fetch("/api/generate", { method: "POST", body: fd });
  if (!res.ok) {
    let detail = `${res.status} ${res.statusText}`;
    try {
      const j = await res.json();
      if (j?.detail) detail = j.detail;
    } catch {
      // 后端没返回 JSON，保留状态码文案
    }
    throw new Error(detail);
  }
  return res.json();
}
