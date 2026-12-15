# Testes da Clean Edition 1.8.3

Na raiz do Master completo, com Node 18+ e TypeScript instalado (local ou global):

```sh
node 03-MANUTENCAO/tests/test-static.mjs
node 03-MANUTENCAO/tests/test-navigation-v182.mjs
node 03-MANUTENCAO/tests/test-rsvp-v17.mjs
node 03-MANUTENCAO/tests/test-rsvp-v18.mjs
node 03-MANUTENCAO/tests/test-album-id.mjs
node 03-MANUTENCAO/tests/test-album-codecs.mjs
```

Para testar o formulário com Chromium e Playwright Python instalados:

```sh
python 03-MANUTENCAO/tests/test-rsvp-mobile.py
```

Todos os sete testes acima passaram na geração desta edição. O teste de interface usa Chromium com viewport móvel, armazenamento e API simulados; simula a redução da altura pelo teclado, não o teclado físico do iPhone. Nenhuma chamada ao Supabase, publicação no GitHub ou teste físico foi executado. O teste de assinatura do áudio depende de um arquivo real da cliente; não está incluído no template. Execute a revisão real do guia antes da entrega.
