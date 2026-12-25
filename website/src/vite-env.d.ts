/// <reference types="vite/client" />

interface ImportMetaEnv {
  /** Tag of the newest desktop release, such as desktop-v0.1.0. Set by the Pages workflow. */
  readonly VITE_DESKTOP_RELEASE?: string;
}
