import pyautogui
import pyperclip
import time
import pandas as pd
from pathlib import Path

pyautogui.PAUSE = 0.5

pasta_script = Path(__file__).resolve().parent
clientes = pasta_script / "dados_clientes.xlsx"
df_clientes = pd.read_excel(clientes, dtype = str)

print("clique o mouse no campo (nome), dentro do formulario, voce tem 5 segundos")
time.sleep(5)

for indice, linha in df_clientes.iterrows():

    dados = linha.dropna()

    dados = dados[
        dados.astype(str).str.strip() != ""
    ]

    for dado in dados:

        pyperclip.copy(str(dado))
        pyautogui.hotkey('ctrl', 'v')

        pyautogui.press("Tab")

    pyautogui.press('Enter')


    




