"use client";

import { useEffect, useState } from "react";
import "./loading.css";
import Egg from "./Egg";

// A link to another page of this site: if that page is not there after a moment, say so.
export default function PageWait() {
  const [on, setOn] = useState(false);
  useEffect(() => {
    let timer = 0;
    const stop = () => { clearTimeout(timer); setOn(false); };
    const click = (e: MouseEvent) => {
      const a = (e.target as Element | null)?.closest?.("a");
      if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || a.target === "_blank" || a.hasAttribute("download")) return;
      if (a.origin !== location.origin || (a.hash && a.pathname === location.pathname && a.search === location.search)) return;
      clearTimeout(timer);
      timer = window.setTimeout(() => setOn(true), 300);
      // the visitor pressed stop, or the line is gone: do not wait for ever
      setTimeout(stop, 20000);
    };
    document.addEventListener("click", click);
    addEventListener("pageshow", stop); // back button: the old page returns as it was left
    return () => { stop(); document.removeEventListener("click", click); removeEventListener("pageshow", stop); };
  }, []);
  return (
    <div className={`wait${on ? " on" : ""}`} role="status">
      <Egg />
      {on ? "opening the page" : ""}
    </div>
  );
}
