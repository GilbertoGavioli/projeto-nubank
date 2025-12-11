import sys
import json
from typing import List, Dict, Union
import taxas 
import sys
import json


def abrir_json(jsonData):

    try:
        data = json.loads( jsonData)
        
    except Exception as e:
        print(f"Erro ao decodificar JSON: {e}", file=sys.stderr)
    # Adexiticione um 'return' ou 'exit()' aqui se não quiser que o programa continue após o erro
        sys.exit(1) 
        # Exemplo de saída do programa em caso de erro
    else:
        print(taxas.calcula_taxas(data))            
       

def main():
   
    jsonRead=''

    for line in sys.stdin:
        line = line.strip()
        
        if not line:
            continue  # Ignora linhas vazias    

        if  line.count(']')>0:
            print("++++++++++++++Linha JSON ++++++++++++++" )
            #print( jsonRead + ']')
            abrir_json(jsonRead + ']')
          
            jsonRead=''  
        else:
            jsonRead+=line  
          
    print( "++++++++++++++ processo terminado ++++++++++++++++")
     
if __name__ == "__main__":
    main()