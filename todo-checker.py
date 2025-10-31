# todo-checker.py
import os,sys
for root,_,files in os.walk(sys.argv[1] if len(sys.argv)>1 else '.'):
    for f in files:
        if f.endswith(('.py','.js','.java','.go','.rb','.md')):
            path=os.path.join(root,f)
            with open(path,errors='ignore') as fh:
                for i,l in enumerate(fh,1):
                    if 'TODO' in l or 'FIXME' in l:
                        print(f"{path}:{i}: {l.strip()}")
