"""Measure peak aggregate process-tree RSS on Linux, sampled rather than cgroup peak."""
import argparse,csv,os,subprocess,time
from pathlib import Path
def scan(pid):
    # Parent scanning works even where /proc/PID/task/TID/children is not provided.
    parents={}; sizes={}; pages=os.sysconf('SC_PAGE_SIZE')//1024
    for proc in Path('/proc').iterdir():
        if not proc.name.isdecimal():continue
        try:
            stat=proc.joinpath('stat').read_text()
            cols=stat.rsplit(')',1)[1].split()
            child=int(proc.name)
            parents.setdefault(int(cols[1]),[]).append(child)
            sizes[child]=max(0,int(cols[21]))*pages
        except (OSError, IndexError, ValueError):continue
    active=[pid];seen=set();rss=0
    while active:
        child=active.pop()
        if child in seen:continue
        seen.add(child)
        rss+=sizes.get(child,0)
        active.extend(parents.get(child,[]))
    return rss

def measure(cmd):
    begin=time.monotonic();rss=0; p=subprocess.Popen(cmd)
    while p.poll() is None:
        rss=max(rss,scan(p.pid));time.sleep(.08)
    return p.returncode,round(time.monotonic()-begin,3),rss

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--csv',type=Path,required=True)
    p.add_argument('--label',required=True)
    p.add_argument('command',nargs=argparse.REMAINDER)
    a=p.parse_args()
    code,s,rss=measure(a.command[1:] if a.command and a.command[0]=='--' else a.command)
    present=a.csv.is_file()
    with a.csv.open('a',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        if not present:out.writerow(['case','seconds','peak_rss_kib_sampled','logical_cpu_affinity','exit_code'])
        out.writerow([a.label,s,rss,len(os.sched_getaffinity(0)),code])
    print(a.label,s,rss,code,flush=True)
    raise SystemExit(code)
if __name__=='__main__':main()
