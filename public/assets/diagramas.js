// Diagramas Mermaid nas cores do site (carregado só nas páginas que têm diagrama).
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.esm.min.mjs";

mermaid.initialize({
  startOnLoad: true,
  theme: "base",
  fontFamily: "Inter, sans-serif",
  themeVariables: {
    background: "#2a1c14", primaryColor: "#33231a", primaryBorderColor: "#d4a72c",
    primaryTextColor: "#f6ece2", lineColor: "#cdb8a3", secondaryColor: "#33231a",
    tertiaryColor: "#2a1c14", edgeLabelBackground: "#2a1c14", fontSize: "15px"
  }
});
