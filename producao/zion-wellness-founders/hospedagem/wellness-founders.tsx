// RASCUNHO da rota nova do Lovable (projeto dd227afd…): src/routes/wellness-founders.tsx
// NÃO aplicado. Mesma estrutura da /oportunidades; só entra com "aprovado" de Bruno + parecer jurídico.
import { useEffect } from "react";
import { createFileRoute } from "@tanstack/react-router";

const ORIGEM = "https://bchaerk-creator.github.io/zion-hotel-ai-developer/wellness-founders/";
const CANONICAL = "https://www.zionhotelgroup.com/wellness-founders";

export const Route = createFileRoute("/wellness-founders")({
  server: { handlers: { GET: async () => {
    const { servirPaginaEstatica } = await import("@/lib/paginaEstatica.server");
    return servirPaginaEstatica(ORIGEM, CANONICAL);
  } } },
  component: RecarregarPagina,
});

function RecarregarPagina() {
  useEffect(() => { window.location.reload(); }, []);
  return null;
}
// Também: acrescentar "Disallow: /wellness-founders" em public/robots.txt (como /oportunidades).
