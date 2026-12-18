README - RPA LANCAMENTO EM MASSA DE CLIENTES

SOBRE O PROJETO
Automação em Python desenvolvida para realizar o preenchimento automático de formulários web a partir de uma planilha Excel, simulando a interação humana com teclado e mouse (RPA). O script lê os dados de clientes armazenados na planilha dados_clientes.xlsx, limpa possíveis valores vazios ou nulos e preenche automaticamente o formulário HTML formulario_teste.html, campo por campo, salvando cada registro em sequência.

TECNOLOGIAS UTILIZADAS
Python 3
Pandas: leitura e tratamento dos dados da planilha Excel.
PyAutoGUI: automação de teclado e mouse (atalhos e navegação com Tab e Enter).
Pyperclip: cópia e colagem rápida dos valores via área de transferência (Ctrl+V).
Pathlib: manipulação de caminhos de arquivos.
OpenPyXL: dependência do Pandas para leitura de arquivos .xlsx.

ESTRUTURA DO PROJETO
rpa_lancamento_em_massa/
rpa.py (script principal de automação)
dados_clientes.xlsx (base de dados de entrada em Excel)
formulario_teste.html (formulário web simulado para testes)

INSTALAÇÃO

1. Baixe ou clone os arquivos do projeto.
2. Abra o terminal e instale as dependências necessárias executando o comando:
   pip install pyautogui pyperclip pandas openpyxl

FORMATO DA PLANILHA (dados_clientes.xlsx)
A planilha deve conter as colunas na ordem exata em que os campos aparecem no formulário:
Nome, CPF, Telefone, Email, Valor.

Exemplo de preenchimento:
Nome: João Silva | CPF: 01234567890 | Telefone: 75999990001 | Email: joao@gmail.com | Valor: 120.78
Nome: Maria Caires | CPF: 02817116230 | Telefone: 75999990004 | Email: maria@gmail.com | Valor: 150.00

Observação: células vazias ou valores nulos são automaticamente ignorados pelo script para não quebrar a navegação entre os campos.

COMO EXECUTAR

1. Abra o arquivo formulario_teste.html no navegador.
2. No terminal, execute o script com o comando:
   python rpa.py
3. O terminal exibirá a mensagem solicitando que você posicione o mouse no campo Nome dentro do formulário em até 5 segundos.
4. Posicione o cursor do mouse sobre o primeiro campo (Nome) do formulário.
5. Aguarde os 5 segundos: o robô fará o preenchimento automático de todos os registros e pressionará Enter para salvar cada linha.

OBSERVAÇÕES IMPORTANTES
Não mova o mouse nem utilize o teclado durante a execução do script, pois o PyAutoGUI controla os dispositivos diretamente.
O tempo padrão entre cada ação é de 0.5 segundos (pyautogui.PAUSE = 0.5), podendo ser ajustado conforme a necessidade.
Para interromper a automação de emergência, arraste o mouse rapidamente para um dos cantos da tela (recurso nativo de segurança do PyAutoGUI).