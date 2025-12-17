# InstagramReelDownloader

![Python](https://img.shields.io/badge/lang-Python-3776AB.svg) ![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

> **InstagramReelDownloader** — ferramenta de automação para scraping e download em massa de Reels do Instagram.

**Descrição curta**

Instrumento de linha de comando que combina Selenium e Instaloader para coletar e baixar Reels de um perfil do Instagram de forma automatizada, com proteção anti‑bloqueio, validações de entrada e gestão de sessão via `user-data-dir` do Chrome.

---

## ✨ Features

* 🔎 Coleta automatizada de todas as URLs de Reels do perfil (scroll infinito inteligente)
* 🧾 Validação robusta das entradas do usuário (disco, nomes de pasta, URL, credenciais)
* 🧰 Criação automática de diretórios de trabalho: `core` (downloads) e `bin` (perfil Chrome)
* 🔐 Login integrado via **Entrar com Facebook** (para perfis vinculados)
* ⏳ Delays aleatórios entre downloads (8–15s) para reduzir risco de bloqueio
* 📥 Download sequencial com relatório de progresso e tratamento de erros por item
* 🧹 Limpeza automática de cache e pastas temporárias ao final
* 🎨 Saída colorida no terminal (Colorama) e mensagens interativas

---

## 🎯 Demo

> *Sugestão:* incluir GIF mostrando o fluxo: seleção de disco → criação de pastas → abertura do Chrome → coleta de Reels → downloads.

> Você pode gerar um GIF usando uma ferramenta de screen recorder (ex.: OBS) ou criar prints do fluxo.

---

## 🧾 Prerequisites

* Windows 10/11 (script desenvolvido e testado em Windows)
* Python 3.9+
* Google Chrome instalado
* Chromedriver compatível (o script usa caminho estático no Windows por padrão; veja `servico = Service(...)` no código)

### Pacotes Python principais

```bash
pip install selenium instaloader psutil colorama tqdm webdriver-manager
```

> Nota: `tkinter` não é estritamente usado neste script em particular, mas em scripts complementares pode ser necessário. `instaloader` pode requerer dependências adicionais conforme a plataforma.

---

## 📦 Instalação

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/InstagramReelDownloader.git
cd InstagramReelDownloader
```

2. Crie um ambiente virtual (recomendado):

```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows
pip install -r requirements.txt
```

3. Ajuste o `chromedriver` if necessário — o script assume um caminho estático (`D:\chromedriver-win64\...`). Você pode:

* alterar a variável `servico = Service(r"<seu-caminho-chromedriver>")` no código, ou
* usar `webdriver-manager` para gerenciar o driver automaticamente.

---

## ⚙️ Configuração

Recomenda-se evitar credenciais em texto plano no código. Algumas opções:

* utilizar variáveis de ambiente (ex.: `INSTADB_EMAIL`, `INSTADB_PASS`),
* criar um `config.example.env` com as chaves e instruções para preenchimento,
* usar uma conta de teste dedicada.

**Estrutura de pastas que o script cria:**

```
<unidade>/:                  # ex.: C:/ ou D:/ (selecionada interativamente)
  └─ <BIN>/                  # perfil do Chrome (user-data-dir)
  └─ <CORE>/                 # pasta destino com downloads .mp4
```

---

## ▶️ Usage

Execute o script pelo terminal:

```bash
python instagram_reel_downloader.py
```

Fluxo interativo:

1. Escolha a **Unidade de Processamento** (ex.: `1` para `C:/`, `2` para `D:/`).
2. Informe o nome da pasta **core** (onde os downloads serão salvos).
3. Informe o nome da pasta **bin** (profile do Chrome externo).
4. Cole a **URL** do perfil do Instagram (deve começar com `https://www.instagram.com/`).
5. Informe o **E‑mail** e a **Senha** do Facebook vinculado ao Instagram.

O script valida cada entrada e pedirá correção quando necessário. Ao final, ele abrirá um Chrome com perfil isolado, fará login e coletará todos os Reels do perfil informado e fará os downloads com `instaloader`.

---

## 🧠 Como Funciona (técnico)

1. **Detecção de unidades:** `psutil.disk_partitions()` lista discos disponíveis; usuário escolhe um.
2. **Validação de entradas:** as funções `V_CORE`, `V_BIN`, `V_SITE`, `V_EMAIL`, `V_SENHA` validam formato, existência e comprimento mínimo.
3. **Criação de diretórios:** `core` e `bin` são criados com `os.makedirs`.
4. **Perfil Chrome externo:** o script inicia um Chrome externo para preparar o `user-data-dir` e depois fecha a janela criada para evitar permissões e inconsistências.
5. **Selenium com perfil isolado:** o WebDriver é instanciado com `--user-data-dir=<bin>` para manter sessão e cookies.
6. **Login via Facebook:** o fluxo utiliza o botão "Entrar com o Facebook" e insere credenciais via XPaths robustos (loops de espera até os elementos aparecerem)
7. **Coleta de Reels:** `get_all_posts_links(nav)` faz scroll infinito, coleta links contendo `/reel/` e detecta fim de página quando a altura não muda por 3 iterações.
8. **Download com Instaloader:** para cada URL coletada, extrai shortcode e usa `instaloader.Post.from_shortcode(...)` seguido de `L.download_post(...)`.
9. **Anti‑bloqueio:** delays aleatórios entre 8 e 15 segundos entre downloads.
10. **Relatório final:** calcula percentual de sucesso com base em arquivos `.mp4` baixados vs total coletado.
11. **Cleanup:** deleta a pasta `bin` (perfil) para limpar cache e libera espaço.

---

## 🗂️ Estrutura do Projeto (sugerida)

```
InstagramReelDownloader/
├─ instagram_reel_downloader.py   # script principal
├─ requirements.txt
├─ README.md
├─ .env.example
└─ docs/
   └─ demo.gif
```

---

## ⚠️ Troubleshooting (comum)

* **Chromedriver incompatível / erro de versão:**

  * Use a mesma versão do Chromedriver que seu Chrome. Prefira `webdriver-manager` para automatizar.
* **XPath mudou / Facebook alterou UI:**

  * XPaths muito específicos podem quebrar. Atualize seletores ou adote seletores mais gerais.
* **Instaloader falha por autenticação:**

  * Em alguns casos, é necessário efetuar login no Instaloader ou usar sessões autenticadas.
* **Downloads incompletos / vídeos faltantes:**

  * Garanta que o perfil não é privado; perfis privados exigem login com conta que segue o perfil.
* **Bloqueios / CAPTCHA / 2FA:**

  * O script não lida com 2FA; use conta de teste ou métodos oficiais de API.
* **Permissões do Chrome / janelas em segundo plano:**

  * Não minimize a janela; o script depende de foco em algumas rotinas que usam `pyautogui` em outros scripts similares.

---

## ⚖️ Legal & Ethical Disclaimer

* **Não incentive ou execute scraping em massa em perfis sem permissão.** O uso desta ferramenta pode violar os Termos de Serviço do Instagram e resultar em bloqueios ou ações legais.
* **Use apenas em contas de teste ou com autorização explícita do proprietário do conteúdo.**
* **Prefira APIs oficiais** (quando possível) para integrações em produção.

---

## 🤝 Contribuindo

Contribuições são bem‑vindas. Por favor:

1. Abra uma *issue* descrevendo o bug ou feature desejada.
2. Crie um branch com nome `feature/<descrição>` ou `fix/<descrição>`.
3. Abra um *pull request* com descrição clara e testes quando aplicável.

---

## 📝 Licença

MIT — consulte o arquivo `LICENSE` para detalhes.

---

## 👤 Autor


**Anderson Pires**
