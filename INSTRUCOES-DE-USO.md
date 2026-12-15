# PREMIUM INVITES STUDIO — Guia de uso
**Clean Edition 1.8.3** | Uso interno. Não publicar este guia.

## 1. Qual pasta usar?

- `PROMPT-MASTER.md`: único prompt vigente para iniciar a produção no ChatGPT. Não enviar ao GitHub do cliente.
- `01-PUBLICAR-NO-GITHUB/`: arquivos do site. Envie seu **conteúdo**, e não a pasta externa, para a raiz do repositório. Para convite sem álbum, retire `album/`; para WhatsApp, o painel privado pode ser retirado. Mantenha rsvp.js/css: o index ainda os referencia.
- `02-CONFIGURAR-NO-SUPABASE/`: SQL por evento, nunca enviar ao GitHub. Escolher apenas os scripts aplicáveis.
- `03-MANUTENCAO/`: backend, migrações compartilhadas, variante Básico, testes e verificadores; não publicar.

O ZIP de publicação padrão contém os seis arquivos de funcionamento e `assets/`, sem álbum. O álbum opcional de teste é entregue em ZIP separado (extraia na raiz para obter `album/`). O Master completo inclui ambos. Não há artes de cliente no template: o arquivo `.gitkeep` apenas mantém a pasta, e a moldura é modelo, não arte final.

## 2. Criar convite no GitHub

1. Duplique o pacote público para a cliente. Abra `config.js` e preencha identidade, data ISO com fuso, WhatsApp (DDI+DDD+número, só dígitos), mapa, contato do estúdio, tema, funcionalidades, Pix, artes, áudio e layout.
2. Coloque os arquivos reais em `assets/`: carta.webp, principal.webp, info.webp, manual.webp, dresscode.webp, presentes.webp (os ativos contratados), preview-whatsapp.jpg JPEG 1200×630, video.mp4 e musica.mp3 se contratados. Use o Prompt Master para formatos e aprovações. Save the Date, lembrete e artes de produção não precisam ir ao site, salvo uso explícito pelo convite.
3. Para WhatsApp deixe `confirmacao.usarListaSupabase:false`. Para RSVP por lista siga a seção 3. Para álbum, seção 5.
4. Crie o repositório do cliente, por exemplo `convite-interativo-nome`, e envie os arquivos de funcionamento e assets na raiz. No GitHub: Settings → Pages → Deploy from a branch → main → /(root) → Save. Mantenha `_config.yml` e front matter Jekyll do index para preview automático. Não adicione `.nojekyll`. Não inclua ZIP, prompt, SQL ou credenciais no repositório público.
5. Em Actions, confirme a publicação concluída. Abra o endereço `https://premium-invites.github.io/NOME-REPOSITORIO/`. Abra com `?editor=1`, ajuste áreas de clique, estilo e tamanho, copie os blocos `hotspots` e `aparenciaBotoes` para `config.js`. Em layout manual, preservar posições. Atualize o cache de config quando editar (`?v=...` no index e painel); publicar e testar sem editor.
6. Verifique WhatsApp Open Graph da página efetivamente publicada (imagem absoluta, 1200×630), funcionamento de links, botão Info, Voltar e Pix. O preview pode ficar armazenado em cache pelo WhatsApp; não confundir com arquivo ausente. Arquivos específicos do cliente, como dois botões Pix, não devem ser sobrescritos por um index genérico em manutenção.

## 3. RSVP por lista (por cliente)

A configuração padrão do Master é WhatsApp. O projeto compartilhado já existente utiliza funções `rsvp` (Básico/legado) e `rsvp-v18` (Premium). Não executar instalação global a cada cliente. A pasta 02 possui os scripts necessários por evento.

| Modalidade | Frontend | SQL novo evento |
|---|---|---|
| WhatsApp | usarListaSupabase=false; manter rsvp.js/css | Nenhum |
| Básico | Copiar `03-MANUTENCAO/rsvp-basico/rsvp.js` e `painel-confirmacoes.html` sobre os homônimos públicos; usarListaSupabase=true, funcao="rsvp", coletarFaixaEtaria=false, semLimiteAcompanhantes=false | `02-configurar-evento-basico.sql` |
| Premium | Frontend padrão; usarListaSupabase=true, funcao="rsvp-v18", coletarFaixaEtaria=true | `02-configurar-evento-exemplo.sql` |

- Em qualquer RSVP, definir um ID exclusivo válido no config e igual no SQL; ativar `funcionalidades.confirmar`. Os dois SQL 02 são alternativas, não executar ambos. Trocar todas as ocorrências do ID de exemplo, nome e opções; usar exclusivamente um evento novo. O SQL de exemplo tem ON CONFLICT UPDATE: reexecutar em evento existente altera regras; não o faça sem intenção explícita.
- Quantidade adicional fixa: `permitirAcompanhantes:true`, `semLimiteAcompanhantes:false`, `maxAcompanhantes:3` (0–20). Livre apenas Premium: true/true e máximo ignorado. Sem acompanhantes: false/false/0. Replicar colunas correspondentes no SQL (básico não usa flag livre); a política retornada pelo servidor prevalece. Para mudar um Premium já cadastrado usar `09-alternar-limite-acompanhantes.sql` com ID correto e sincronizar config. Não apagar confirmações antigas.
- Execute o SQL 02 escolhido no SQL Editor do Supabase compartilhado. Não exponha a chave privada do projeto; a chave publicável já existente é adequada ao frontend. Não publicar `service_role`, `sb_secret_`, secrets Resend, senhas, links privados ou dados de convidados.
- Painel: abra `04-gerar-link-privado-painel.sql`, substitua evento_id e nome do repositório (slug), execute e copie a URL completa retornada, incluindo `#chave=...`. Entregue só à responsável. Executar novamente revoga a chave anterior. Se apenas mudar o nome do repositório mantendo o mesmo evento e chave válida, ajuste a URL sem girar a chave. O painel não é público sem a chave, mas a URL completa é uma credencial.
- Teste: confirme titular sem acompanhantes, com acompanhantes, limite fixo e livre conforme contratado, faixa etária, remoção intermediária e preservação dos demais, alteração Sim→Não, retorno no mesmo navegador e download Excel/CSV. Verifique que chave errada ou ausente não revela a lista. Remova registros de teste por procedimento autorizado, não registros reais. Identidade por navegador não impede duplicatas em outro aparelho; não vender essa garantia.

### Notificações (opcionais)

Com domínio remetente verificado no Resend e autorização da cliente, configure `RESEND_API_KEY` e `RSVP_EMAIL_FROM` em Edge Functions → Secrets, uma vez. Edite `03-configurar-notificacoes-email.sql`: `v_evento`, `v_nome`, `v_destino`, `v_ativo` e `v_excel`. `v_ativo=false` desativa; true envia ao registrar/alterar de fato; `v_excel=true` anexa XLSX até 5.000 inscrições. Acima disso a lista continua no painel. Falhas no envio não cancelam a confirmação. Consulte logs e teste com destinatário autorizado; e-mail/Excel contêm dados pessoais.

## 4. Música, vídeo e navegação

Em `config.js`, `funcionalidades.musica/video` ativam o uso; confirme caminhos em `artes`, volume e vídeo mudo em `midia`. MP3 verdadeiro ou M4A AAC-LC; não basta renomear extensões. Use ffprobe ou a ferramenta `03-MANUTENCAO/tests/verificar-audio.py` para verificar assinatura do arquivo (não substitui decodificação real).

O bloco `navegacao` já vem com links na mesma aba, pausa em segundo plano, retomada quando possível e restauração de tela/tempo do áudio. `retomarMusicaAoVoltar:false` mantém a música pausada e oferece toque; pausa manual tem precedência. `repetirAnimacaoAoVoltar:true` impede restaurar após recarga; não força repetição se a página continuou em memória. Não criar abas intermediárias por padrão. Aplicativos externos podem ter comportamento próprio. Teste primeiro toque na carta, vídeo/skip, saída para Maps/WhatsApp, retorno, bloqueio de tela, pausa manual e opções de recuperação em iPhone e Android. Não alterar Supabase para esta correção.

## 5. Álbum V6 — somente TESTE com imagens fictícias

**Atenção:** o modelo anônimo não é adequado para fotos reais de convidados sem proteção adicional. O bucket `fotos-eventos` e a galeria são públicos; `originais-eventos` é privado, mas permite uploads anônimos por pasta. QR Code e ID não são autenticação. Não desligue `modoTeste` como substituto de segurança. Para produção, implemente autorização por evento no servidor, buckets privados/URLs assinadas, limites de envio/rate limiting, moderação, retenção, consentimento e exclusão segura; revisar RLS, orçamento e logs.

1. Use o `album/` opcional do Master ou ZIP separado. `config.js` do convite: `album.ativo:true`, `album.link:"album/"`. No `album/config.js`, defina o ID exclusivo até 35 caracteres ASCII minúsculos, números e hífens simples; título, subtítulo e paleta. Não usar `/`, espaços, acentos, underscore ou ID de exemplo.
2. Substitua moldura por PNG 1080×1920 com centro transparente. Edite `v_evento` em `02-CONFIGURAR-NO-SUPABASE/CRIAR-ALBUM-TESTE.sql` com ID idêntico. No Master completo, rode `node 03-MANUTENCAO/ferramentas/verificar-album.mjs` (Node 18+) antes de executar. Se falhar, não publique nem execute o SQL.
3. O SQL pressupõe o projeto com `public.fotos`, `fotos-eventos` e `originais-eventos` já existentes, não os cria. Cria/atualiza as quatro políticas do evento e compatibiliza MIME types; não desliga RLS. Execute apenas para testes com ID válido. As pastas aparecem no primeiro upload.
4. Teste envio, miniatura, galeria e compartilhamento com imagens fictícias. O código detecta assinatura real do canvas e utiliza WebP, JPEG ou PNG com extensão/MIME corretos; originais preservados no bucket privado. HEIC/HEIF depende de suporte do navegador; use JPEG quando não decodificar. Mantenha limites existentes (versões decoradas/miniatura até 5 MB; original configurado em MB).
5. Remova somente os objetos de teste (original, decorada e miniatura) e linhas correspondentes de `public.fotos`. Preserve buckets, políticas e fotos reais. Gere QR apontando ao álbum publicado, valide celular. Não use esta configuração anônima para produção real.

## 6. Manutenção global (apenas quando necessário)

Pasta `03-MANUTENCAO/supabase/`: instalação nova conforme estrutura vigente: SQL 01, 06, 07, 08; SQL 05 somente se necessário para migração de instalação antiga que ainda não tem suporte a Excel. Confira o esquema e faça backup antes de executar migrações; em projeto existente aplique somente migrações faltantes, em ordem. Consulte comentários dos SQL. A estrutura do projeto compartilhado não deve ser recriada nem alterada a cada convite.

Publique `functions/rsvp/index.ts` como `rsvp` e `functions/rsvp-v18/index.ts` como `rsvp-v18` conforme necessidade. `config.toml` mantém Verify JWT desativado para o fluxo de convidados; a autorização é feita internamente pela função. RLS permanece ativo e listagem exige credencial privada válida; chaves de serviço somente no servidor. Rate limit por hash de IP e token aleatório por navegador/evento, sem unicidade absoluta entre aparelhos. Não substituir o backend legado por Premium. O pacote atual não exige migração nova.

Testes locais: veja `03-MANUTENCAO/tests/TESTES.md`. Guarde o ZIP Master original e trabalhe numa cópia. Atualize arquivos, execute testes, confira deployment real e teste físico antes de entregar. Não fazer alterações em convites antigos sem solicitação explícita.
