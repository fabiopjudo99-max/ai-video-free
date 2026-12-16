import json,sys
sys.path.insert(0,'/home/hatch/workspace/experential')
from explabs_smoke import call,BASE_URL
prompt=open(sys.argv[1]).read()
body={"model":"deepseek-v4.1-flash-1017","messages":[{"role":"user","content":prompt}]}
status,payload=call(f"{BASE_URL}/chat/completions",body)
print("status",status)
if status==200:
    txt=payload["choices"][0]["message"]["content"]
    open(sys.argv[2],'w').write(txt)
    print("chars",len(txt))
else:
    print(json.dumps(payload)[:500])
