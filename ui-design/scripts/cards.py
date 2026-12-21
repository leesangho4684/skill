"""Build compact Markdown views for hosts that only expose text references."""
from knowledge import read, base
import argparse

def fields(row):
    return ''.join(f'- {k} — {v}\n' for k,v in row.items() if k!='ID')

def render():
    sources, guides = read('sources'), read('guidance')
    for key, contract in read('modules').items():
        row = {**contract, **guides[key]}
        links = ' · '.join(f"[{sources[k]['자료']}]({sources[k]['URL']})" for k in row['근거'].split(','))
        yield key, f'# {key} {row["담당"]}\n\n'+fields(row)+'\n'+links+'\n'
    yield 'palettes', '# 팔레트\n\n'+'\n'.join(f"## {key}\n\n"+fields(row) for key,row in read('palettes').items())

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    for key,content in render():
        path=base/(key+'.md')
        if args.check:
            if path.read_text(encoding='utf8') != content:
                raise SystemExit('Outdated '+path.name)
        else:
            path.write_text(content,encoding='utf8')
    print('Markdown views OK')
