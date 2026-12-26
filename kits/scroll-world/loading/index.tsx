import "./loading.css";
import Egg from "./Egg";

// Shown by the style sheet alone, so it is there before any script. FarmLoader moves the bar.
export default function Loading() {
  return (
    <div className="load" id="load" role="status">
      <Egg />
      <p>waking the farm</p>
      <span className="ld-rail" aria-hidden="true"><i /></span>
      <a className="ld-more" href="?plain">read the plain page</a>
    </div>
  );
}
