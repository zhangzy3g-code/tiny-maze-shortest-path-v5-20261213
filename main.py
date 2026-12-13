import sys, re, glob
file = glob.glob('/input/*')[0]
sys.stdout = open(file.replace('in', 'out'), 'w')
for text in re.split('\d.*\n', open(file).read())[2:]:
  w = text.find('\n') + 1
  text += '#' * w
  dist = {text.find('S'): 0}
  queue = list(dist)
  for node in queue:
    for nxt in node + 1, node - 1, node - w, node + w:
      if nxt not in dist and text[nxt] > '#':
        dist[nxt] = dist[node] + 1
        queue.append(nxt)
  print(dist.get(text.find('E'), -1))
