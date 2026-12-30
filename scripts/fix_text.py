import json
import pathlib
import re
import sys

fixes = {
    "Use路径lib": "Use pathlib",
    "e零-cost abstractions": "e abstrações de custo zero",
    "prefira并处理 explícito": "prefira tratamento explícito",
    "Nulabilidade平台类型 vindos do Java": "Nulabilidade de platform types vindos do Java",
    "Effects,资源 safety": "Effects, gestão de recursos",
    "Pitfalls de电影 first-use JIT": "Pitfalls da latência de first-use do JIT",
    "UseKeyword arguments": "Use keyword arguments",
    "NTE: partial matching e NAs em comparações": "Partial matching de argumentos e NAs em comparações",
    "sintaxeRubIES": "sintaxe Ruby",
    "Feche资源": "Feche recursos",
    "Falta de Freedata": "Falta de liberação de memória",
    "EINTR: environment, config 12-factor e graceful shutdown": "Environment, config 12-factor e graceful shutdown",
    "parametros": "parâmetros",
    "e N+1,DataLoader": "e N+1, DataLoader",
    "compatibilidade向前/向后": "compatibilidade para frente e para trás",
    "850: deep pagination": "Deep pagination",
    "chispark": "pytest-spark",
    "envados em manifests": "expostos em manifests",
    "Falta de liberação de memória em ponteiros/manual memory": "Falta de liberação de memória em ponteiros ou alocação manual",
    "documentação manual que divergente": "documentação manual divergente",
    "tempo deFeedback": "tempo de feedback",
    "que非法 validam nada de real": "que não validam nada de real",
    "cobertura deCharacterização": "cobertura de caracterização",
    "\" flamegraphs\"": "\"flamegraphs\"",
    "-byte alocações": "Alocações por frame",
    "widget,金色 golden tests": "widget e golden tests",
    "ORáculos": "oráculos",
    "Aprovação/assine sem replay protection": "Aprovações e assinaturas sem replay protection",
    "HTML: caches agressivos": "Caches agressivos",
    "PHP moderno:tipos": "PHP moderno: tipos",
    "N+1,DataLoader": "N+1, DataLoader",
    " \" helmet / security headers\"": " \"helmet / security headers\"",
    "pytest-spark / pytest-spark": "pytest-spark",
}

for arg in sys.argv[1:]:
    path = pathlib.Path(arg)
    text = path.read_text(encoding="utf-8")
    for old, new in fixes.items():
        text = text.replace(old, new)
    leftover = re.findall(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]+", text)
    if leftover:
        raise SystemExit(f"Caracteres CJK restantes em {path}: {leftover}")
    data = json.loads(text)
    path.write_text(text, encoding="utf-8")
    print(f"OK {path.name}: {len(data)} especialidades")
