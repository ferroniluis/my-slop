"""Replay a stream of resolution inferences against generated input clauses."""
import lzma

def encoded_integers(stream):
    value=shift=0
    for block in iter(lambda: stream.read(1<<16),b''):
        for byte in block:
            value |= (byte&127)<<shift
            if byte&128:
                shift+=7
                if shift>35: raise ValueError('invalid integer')
            else:
                yield value
                value=shift=0
    if shift: raise ValueError('truncated integer')

def encode_clause(lits):
    pos=neg=0
    for lit in lits:
        if lit>0: pos |= 1<<lit
        else: neg |= 1<<(-lit)
    if pos&neg:raise ValueError('tautological input')
    return (pos,neg)

def check_stream(proof,original,units=()):
    clauses=[None,*original,*(encode_clause((u,)) for u in units)]
    steps=refs=0
    with lzma.open(proof,'rb') as file:
        numbers=encoded_integers(file)
        for length in numbers:
            if length==0: raise ValueError('inference without premises')
            previous=0
            for i in range(length):
                delta=next(numbers)
                previous += delta//2 if delta%2==0 else -(delta//2+1)
                if not 0<previous<len(clauses):raise ValueError('unproved premise')
                a,b=clauses[previous]
                if i==0:
                    pos,neg=a,b
                    continue
                pivot=(pos&b)|(neg&a)
                if not pivot or pivot&(pivot-1):
                    raise ValueError(f'non-resolution inference {steps+1}, premise {i}')
                pos=(pos|a)^pivot
                neg=(neg|b)^pivot
            clauses.append((pos,neg))
            steps+=1;refs+=length
    if clauses[-1]!=(0,0):raise ValueError('final clause is nonempty')
    return steps,refs
