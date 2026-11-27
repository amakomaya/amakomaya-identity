import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App";
import "./generated/colors.css";
import "./generated/typography.css";
import "./generated/spacing.css";
import "./generated/ui.css";
import "./styles.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
