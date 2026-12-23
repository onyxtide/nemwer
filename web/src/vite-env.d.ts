/// <reference types="vite/client" />
interface ImportMetaEnv {
  /** 1 in the build for the apps. */
  readonly VITE_APP?: string;
}

/** The 3D figures, drawn by @google/model-viewer. */
declare namespace preact.JSX {
  interface IntrinsicElements {
    'model-viewer': preact.HTMLAttributes<HTMLElement> & Record<string, unknown>;
  }
}
