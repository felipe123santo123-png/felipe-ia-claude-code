# Evolution API — números do vídeo e de onde vieram (conferido em 20/12/2026)

| Na tela | Valor | Fonte |
|---|---|---|
| Estrelas | 10.400 | API de busca do GitHub, repositório `evolution-foundation/evolution-api` |
| Forks | 7.520 | mesma consulta |
| Última atualização | 18/12/2026 | último commit do repositório |
| Versão | 2.4.0 | `package.json` do repositório |
| Preço | R$ 0 / "100% gratuita", "Sem cobrança em nenhum momento" | docs.evolutionfoundation.com.br/licensing (print real) |
| Limite de mensagens | 0 ("sem limite de instâncias, sem limite de mensagens") | mesma página (print real) |
| Ativação obrigatória | a partir da 2.4.0, pede e-mail e telefone | mesma página (print real) |
| Integrações | 9 (Typebot, Chatwoot, RabbitMQ, Kafka, SQS, Socket.io, Dify, OpenAI, S3/MinIO) | README oficial, seção Integrations |
| Conexões | 2 (Baileys/WhatsApp Web grátis; Cloud API oficial da Meta, "may incur per-message costs") | README oficial |
| Servidor | Node.js 20+ e PostgreSQL ou MySQL | README oficial, Prerequisites |
| Não oficial | Baileys "relies on the web version of WhatsApp and may have limitations" | README oficial |
| Plataforma paga (outro produto) | Essential R$ 297/mês | evolutionfoundation.com.br (print real) |

Marcados ILUSTRATIVO no vídeo: o desenho das 2 conexões e o desenho do servidor.
Voz: Kokoro `pm_santa` (local, grátis), velocidade 1.20 (~185 palavras/min) — provisória no lugar da MAI_03.
Testadas: pf_dora, pm_alex, pm_santa e 4 misturas; pm_santa teve a entonação mais variada (desvio 4,6 semitons vs 3,5 da pm_alex e 2,7 da pf_dora). Amostras em `amostras-voz/`.
Para regerar: `python3 build.py` e depois o render do HyperFrames.
