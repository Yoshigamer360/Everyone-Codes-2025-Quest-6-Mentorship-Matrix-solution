
# 15/11/25

# Part 1

notes = 'ABCbaABbCcCacBAcBAbBabCBbACbaBcCbcbBBBacAaCaAAAcBCAccaCccaAbAcCaCbAcACCbbcbBAaaBbccAbBBACcbBcaacAAba'

combos = 0
for i in range(len(notes)):
    if notes[i] == 'a':
        mentors = 0
        for j in range(i):
            if notes[j] == 'A':
                mentors += 1
        combos += mentors

print('Part 1 answer:', combos)

# Part 2

notes = 'ABCcbCAbACACbCAbcaAABBBCABaaabbabAbCCBcabCaCBBcBabBAacabAAbCAacbbbABBbccccCBCcacAcbCCbAcBacbbaACCbCBBCBbbBAbcBbcabBBabbBBBcbaAcbbaCcAaAaaCabcACbABaCBaAbbaBAaBcCBcbAbacBCaAACaaACAaBaAbbaaBaacBCACBccABcbBcaCacAaABcCbbcccacCbcCaaAabccaBaCbbcBbbBaBBACAaCabcACCCBbaCcBCaaccCBbCacaBbAcBABcbAcCcbBABBcaaaBbB'

combos = 0

for i in range(len(notes)):
    if notes[i] == 'a':
        mentors = 0
        for j in range(i):
            if notes[j] == 'A':
                mentors += 1
        combos += mentors
    elif notes[i] == 'b':
        mentors = 0
        for j in range(i):
            if notes[j] == 'B':
                mentors += 1
        combos += mentors
    elif notes[i] == 'c':
        mentors = 0
        for j in range(i):
            if notes[j] == 'C':
                mentors += 1
        combos += mentors

print('Part 2 answer:', combos)

# Part 3

notes = 'baAbCCbbBbcAACaAABabCAbcaabcCCccbCcabCbbABBBAaAAAACcAaABBCbcAcAaBccabcCBcCbaBAcCaaaBaBcBCBBBAabBBBBbcbaABacCbBbcAcAACbaaBBCaAaBCCCCbBbCAAaBBcbaCbACCbCbbCBaaACaCABacaccCbAAACcaacCBbCACaCCBBBbbbBccBaAcCbCAbACbBAABaCAabCCaacAABAABCACCAcAAACCCBAbCCaACCABBCACCcBbABbaaBcCcAAaAcBaBbabcacbBAbAAaBCaABAbBbbababbCbCcbAcCbcaBaCcBCccbaacbbcAcBcCbCcbbaAbaaCbaCcaBABaBAaBCcCCbBBaaAcAcaacbaBccCCBAbBbCbaaBAbCbBACBCCACbAAAaaABbAbABBAaCBCcbbBACABbbbabbbacaBCAccBAbCCBbBAbBACBAAbbCCACBAcBCbcBBBAAACAcACAABaBACBaAbaaCBbBCaaBcbACacAAACaABBbbBcAAbbcbcaAAABcCCAcbabbacacabCbbbCbBbCCcBAacccabacbcCbbABacABcAaAAAbBccBcCcCaAABCaBbCCcabCcAcBbbBCCBAaCBAcaBabbcBACAabCAaAACBccbccABCcbbbcbBACaaAccCBCbBCcCACccBAaABabbAcAbcCCbBabCCACaBCACbBBcCcCacAAaCabCCabcacaaCBBBCcccCbaccBcAacbCACAABCbbbCAAcaaccCAaBabbcbAbcbBBCBBbbAABAaAaCbACABAbCAACbaBacaBbaBBCcCcaCCabbaCacbaAcBCBcCAcABbAcaCcCbcbcCCCbaaAbaBaCaBBaaCBCcbBBcbCBBaAcBAaBABCCcbCbCcbCCBAAcAabAaCacbaBCbaAabBcBabaABaABAbBacbcaaaBabbBcACcACBcbCaBCABbbaAAACBBBbBAbAaCccBCbacBccbBCcCBAcaCabcAcaCBacbbAACacbCBBbccbccbCAbAAccaccaCAAcbCCbCAaBBbBACccAABCcAcBBccbccabcAaCCcbbCbbBbBBAAabAAcCAcBCBcAbccabcabbBBcACbABBCBCbaBCaCBCbBAcBAAccaBbbCaBccBaaaacAacCaCcbCcCbAcbaBCCCCABcaAbbAcBAcBaCAACbcbbcaabbcACcBbcBcACaBACbaABCBcABbCbbaAABaaAAaBbBbbcAcaaccaAaBCcbCBbbbAbAacabbBaACAbAcAaCBACbAbbAbCbCcACcBcCBCBAcbABAcACACbabcbABBbBBBabcAbaaAAaBaAACabCaaBcccCabcBBbCbbBcBcbBaCCBaCAcABCCbBAacbCACbCCaACABBcAcCcaBcbBAbbACacCcaABCcbacCACaBcABAAaBaBcaaCBbcBbBAcBCbCbbbCCcBaABbBbcACCcbBBBBAbCAAcAacAACaCcccbcbCbCAcccAbbbbBBCCBbBaaccabbaBacbAacBbabBcaCCACcCCbCcCBbbaCcaacabcABcbbaAacCBbCaAbbabaAabaAABacaAaCABBBACBAaCbBaaCBcccCCCcABcaCCcAbAcBACBABAAAbaBbCCacABCCaacbccBcACbAcBACbccBBbBAcccbaBccCAbAAaabACAAcbCcBccbCbcBAABAbBBcbbccBBBcCaBaaCCaCBaaACAABcAAcACAAAbaCAaCbcCAAaAaCAacbAaAaCacbBCccBccAccCaBaBBccACaaBBbBbcBCcaCBbacBbbbbcAbcBCcBaBBBabCbCCCacCBbBaaCAcBccaCaBCCAacBACbbBcbBaBbBaabAaaCCCBBcaaAAACbabBCaAbBCABACBBCABaABBBccCbcCaaaabAcaABcabCAACbbccACcAbccBBbBCAbbBbCcaaaCCCBBcbBBaCCcCcaaCbAacACAbbcaaABaCBBcBaAbacbcaAbbCaBCBAAAaCCCBBCBcacbaCCaCBcBCBBbacCaCAbBaaCAabbcbabCBcaABCBBcaabBAbccbaBbCCAAaAcAbbACBbABcCBcBCbAaBBbbAAACccbcAaAAabBbaCBcbBbBABCBcBbcbcaCCaaAbAbbBBaBCCAcbbBAcBbBcCbacBabCacAAacCbCAcaBbBcBACaABBCcbBCbAaaaCCCaAcCaBAbAAcCbAABacAAaBAaCacBbAABACaBBAaabaAcAaBAbaCCBaBAcacabcbaAcBccAAcCCBBBaacbBbCcBbABaABAcACaAbbAaBBAcAaBcABacBCaAABBaaCabBcCBCaaABCCBbAacccbBBcAaCBbcaCbbbbBccccCBbCcccaBcCbABcBAcBCCAcBcBcabBAaAbbcaaBCaBbCCcBCBAcAbccAcCCBACACbbbabCaaaaAAaBbBaCBbbCAabCCbbCCaBaCCbbaCBBcCAAccccACAAbCBcbBCBBAaAAAcaaacCbabaacaaCCAbBCcaBacCcaCaAaBCcAcabbbCcbcBcABACcAAACACABAAAAcCcBbbAbCBcAAaaCABBaaABBccACAbCAbabcCBACCaBAAcbbCcCaAacCbBBcbabBaaAbAbcAABabBcbCBBCaaabaAcababaAAbAaBCcCcbABcaBCCABaCaACCcBCBCcaaCbcBbcBCAcCbccccABbBBAcccCAaabaaBCaACBaCcaBcacAaAbCcBCBacaCbaCbccBbBBaAbccABaaBCCBbBCbabCcaBBBAcBCBCbABBACAABbabCBaAAABBBBbbCaaBBBbacABcCbcCBcabAbCbBCcCcCCbbaAbCbacbacBCaAAaBCbabacbCabbBcacaccCcabAaBCbaBBCaABaaccBAcacaBAbAAccaACAbAACACCBcbcAacBcABACCCCCaCcCCbBaBaBbaAcbbbaAAAAbcbBaBBCaAccCBcbCCbbbBbcCAcBbCcAcACacbcCBABbcaCCBaaaabBAACbBBaAcbBacbAAbAcACbaBbCcBcAbCAbCaCaACBBCBACcCcCabCBCabbcacABcbCCACbABccBCAabABCbcbaCcCcCbbAACCBBBabCccCCacBAaaAABbcCcaCACacBbbbaaABaAAACbAaBaabcCbAAABBaCBaBbBbAAbBBCAbBCBcaAacCABccAABcABBbcbCabaBAbbcABABbBcbcbcbacaBCaaCbaaaBbAaABaCbcabBbcACCCabbCbCcccccBbCAaBBbbAABaacCCCcABAcACaBAaababBbacaccaaBcbAbcaacCBCBCBBCBBcabbaBBCAaCCaCCCACbbBCCcCcccABBBcAcCbbCcAaCBBBCAbabbbAcAABbBbAAccccbaabBbCcCAaabcBcaCcCBcbabCBcBbcBcBbAaACbAccBcbcaCccabAbAbcBaABcBAcBCbBcCcABABbcCbCCACaCBaAcccbccBcAccaCcBaaAcBAbabbbCCBBbABbaAcbBbbcCCBbaBbaABcCcCAAacaCCCcBAbabcbCAcaCaAbBBCacBCCcACaaACAbcBbCCcBaabCcbCBbaCAaCbAcaCAcccBCcBCCAaBBBBABbaacCAaacbCaaaaABbcCBCCbABbcBbaCbCCaaCbBCAbbCcaaAcBcaACABBccAbAaacACACCaAbaAAABbaAbCacBccBbcAAcAbbBBCcacaCbAbbaaBCBaBBABCAcbcCbbBaBCcbAbBbaaacAACacCbCacCACcbcCBcCabcBaCAAbbCccBabcBBBAAabaCcaaCCAcccbaCAccBBccbBbbAAbcBBcCCcABABbaAAAcaAccBcbcCCaCbBcaaBbCacAAbcABbBCcbcBBAbBacBcbAcBBcACCCCaacCCcCCBaAaAaCbaccAbaaAbaaBaAbaBAbbaaaAaCAAbaABCbBcbCbBCBBCCCCcCCabACbBCCCaABABCAcccbbABACCaCbCACCCccabccAACbccaBAcAcABAbbbCAbacacCcABaBbaBAaCBcAcaccCCBbCBbAaBcacABAcBCcABCCBBcAaBbAcAccaACABBcABaaaaACABaBBcBaBBccBcBBacBCaCAcbbBbBcBAAbabBabaCBBCCAAcCacBAAcaabCCCCbbBAcbcbABaBBBBCBABaCBBCCccbBbbcbBbBBCAAcbABBaaaBacCbBCBAACAABCBCabbCAAabaBabacABCacaCCBCacCAbaAcAACaaBbCaaABCbbcacbbbAaaCccbBaBBCBCCbAacBAbCBCcbbCabAaBaaBABAbbcaBBCcbcabaBbBBbbBBBacbCAaCBaBAaaCBAaBBaaBaaBbcbaaAbbbCcaabbbacAbABBcAAAcCcACcBcaACbcAabcBABbAacAcbCaacACcaabbAbabBabBbaBAbcaAcBCaaCAabBaBCBcCbCbbcbaaAbBCcACBbaBbbCccbcaAccCBaAbCCABcCaACCaaAcaBbcAacCbbBBAbCCcBBbAbAAaaBACBBBBBbcBABCCcAbcaCBbccbaBbBacbcBcaBBcAbbcaBbBCBbccaABcCCAaACcAacaAacACCCaCcBabbACBAaCAbbccaAcBcBAabbaCaCacAbbcaCaCABcabbcccBBacaaacCCcAACACBACabcAcbCaBABbbACABAacACBbcbcbCACABCAbBBBAAbCbbbaBcCaaCCbBbbCBCcAcCCaBaaccbcbABCaCabccaAaacABBBabCabCcACcbAccCaAaaCaACCaaaAaBcbbbaCBBcaABcBccBcCcBCbCCacCBBaaaCCCAcAbbabbBcAcBaCcaaccCBcAcAccBCCBcaCABBbAcAAAACbaBcbcacaCBBBbCbBcAaaaacAAAbbbBcabbCcbBBABCBcBACBaacCAbACaCCaCBCcBccCbAABCCBcbCcAcabaCcAaACBCCBcbACccccACACcAbbBCBcaACcBAccACaBcbAabABBCaaAaCacabcaaCAACCaAabcaCBAaacBbCbAcCCBbBBacCAccaAaBbbaABABcabCCacbCABCccbBBCcaCaAbcbCbcaCbcCcaCbAbbBACAaACAbACCCcBCbBaAcBABCbBbabACbCCbBAaCAbbabBCBABCbBABaAACBCcBACAAACBbacAaaaBCcbaCCAAcCAaBCABAaCacCcCCCBCBBACBBBAbaCCacCaBAAAcBbccbBCbCCBbbACBaaACCCCCaABaaAbcbaAcabaBCbCCbCcAACBbbAcABbaBAacAAabbcCBbACCCBAbCBacACbAcBACcBBabccbBBBaccaCCAcBCcACABCbBccaBBCaaAacBaCbBBAbabaCCaCbcCaCbbABBcCbBaBaBAaaaAbCAAbBBbBACBacBcccaABAAcabBbcbbcAcAbabcBAbBAbcbbCBAbaCBabaBccCcCbBcacbcBAAbCAbabBCccaBcCbcACcbbCAcAbCaaaCacAaACabbCabAAaabAcccACCcbcACBacbabCCaaaaAabccbccbCBbBcCcCAAAabbaCBccAAaabCcabbABAaAcCBaCaccbcbcAbcCBaCAcBaBBAAAAaACACABbaAAbBCCcaabAbCbBbcaBcaaCCbcbCbbBcCCcccaBbaaaCccbAcCCaBBaBCAabBbcCCbCcBBacCcCBbcbacBbCabaCaACBcbBcCcAaAbCcAABcCAbCAaBbAAcbAbACcBaaABaacAbBbaBCCACacbbAACAaabbBAcaaAAaaBACACCabcAAbCaBccbaACCbBaABCaCABcBBaAABbCccBccBcAcAaCCbabCAcCbAbaaBBBbCCaCabBacAcACCcaBccbcBbCACaaCBAabBBcaAbaCacCBcbcBCcBaAcccBAACbaaBBCbAABaaBcCCAcBCAcBBAACbbcaaBaBBBacCabCAacAacCbcCBbcAAbCAbbCaCCBaAcBbAcBbBBBbbaaCBBBABCBAAAcacbcbaBBCCcBcCBBbaCABbbAbBAbcBccBBabaBcCBAaBBabBBcAaaBCBcBCCABCBbcaCbBCaBBaBBbACbbbAbAabababCCbAaAAAaBaaABBBCaaacBCbBbBBCCCbBBbaBbAcBACCacCcbCBcBcBbcBabABACCcABbcBAABAAccCCBACAbaaBbCBcabccBcAACcaCCabBABCbBbABcBBabcCbCAaAcBACaABCCbaaabaAAbabCCccACBbBCaaACBBcCAbaAccccbbcCACabbbccCbBbCBbCaAbaacacbAaACcbcAcBbbcbCbABcaacbcABACBACcbCcAacAbAabAbCcCaBacCCbCAbCCacBccbCBCCaaAccACACBBBBAACCBcacCbbbaBBabAcCbCBAaabaaCBcCCBaCCaCcaAabAbbAaCcCabcBcBbCabAacBCABBcbbcAbbaBbCbBCccbBbbAbAbaBBAaBcAbbCCaabaBaBbaBCaBabCbABaBAaCbCBCAAbcAACabbcabABBAbbCACCBBCBAbBbCacaACBaBBCAbCcBAcAbAACBabCCCBbcBaBCaBaABcCCcabCabBBBbAAAcaAcaacbbaCcAcaCcabAbbCaABBaABBbBaaabccBaccAabccBACcACbcaAbaAbACBbcAcbbbaBbABCbaBbaBbbBAAAaAaBacbcCCacbBCCAcCACCBcBBbABcaCabcAbCCAACCcAcCbabccCcbAABCAaCabBaaABCaaCbaCcbacbBbaccBACcBaBAccAcABCBBAbBBbaCBbbBCbACBcaBAbcCACcABBCAAAABAcCBbBBCCACCBcBaaABbaAbabAAbcBcCcbbbAcAaabAabacbBbbCaaACaAbBcABbBbCCcCCcbaCABCbcbAcCBacAAcBCCbaaBCccbcAcBBBABbCbbAaAcCaCcAaBcCbBcBcbcCCBcCbaaBCacaBcBAaAbBbBABbBCabCBBaCBcAcbbbccccbcAcCcCcAbBaacacBCAACCBcbCAaBBBaaBAbcCCCBBCBaaccCbBBbCCbaAbbAAAbbBCaCBaAAAcAaACcBbAbCbaAbcACBbbabCaBabbCAAcCbabcaabaBCbaBcccBBCBaaAACbBccCaBBbacaBbbabABbbbBBAaAccBbbcacaaaAACBCAACbcacbcBAAcaBAcBacbbBaBAaAACaCaCbAbaaCBBaACBcabaaCcCccCbcbBacCcCBbbBbbcAabCCbBaaccCbABAcbBBCCbCAcaCBAaaCbabAacBcAAcAaBcBbCbaBAccAAABcBbcbabAcbcACaCcBBbaBCBaCcABABaAaCAacCbCBbcCCbCcccaAcbaCBCacACbcCcaCaBBcCbbCcCAABaCBcACacccbacaAcbCaBBBbbAACbBABAAbCbcccBAbaabCBaABacaBabABBcbAABaabaaAcAbBcaCaBAcBCAaCBCbaCABAaCaAcCCaAacBaCAccaBAccBabBaBACCBccBCccaCACbBCaBbCaCCBAaCCCBCBaccBAAAcbBCBCACbaBbBABcAcCACcBcccABbABAccCaAccCcaCcCaCcCCCCAbAcaCaBABbAabCCCCcaCBACcAABbbBabbccCCCbbaCBBcCcaaaBBbbaCbaaBBCbcCCCbaBAaaAccaBBccbCBBbbbaaACCAaBCABcaaAbAcbBcCBBCcCcbABbAAbaAccBbBABBcAbBbAAcCbbbAaCaABCCACacCbbBCCbbaAcaCabcCaACCbBabBBaBABACCcAabBCcbCACBcCcaCbaBCBCcBCbBBacbaaCabcaAbcbbcCbbCBabbbACbcccabaBBCbaAaabBCBBcbbbcCAACCBBACAAaabACcaCBbcCBbbBbcCAcCbbcAcBbccAcbabCcACbcBcCBACaaBAAbBBaBaaAccabCCccBACAbBacCAcbBCBaCbBbbCaCcCcCCCcACCabacaAAcAbACCaBbBCBbABacCcaAbbCAbACBbCACAcCBabAbAccBBAcbccBbcBAcABCAAbbaBbBcABabBbBBCAaCbbCCacBBbcbABccBaacACaCcAacBBBcCaaaBaCABaACcaaCCCBBcCbCbbCaaAccBaACCaCbcaaacCBCcbaabCBBAAAcAacbBCCACCcCACBCCACBBAaBABAcbCccbCaAaCACbcBcacbabCABbBCBcBbaBCCbcCBCacaAbABBaABaAABCCcABCaBaabcabaBaaaCcAcbCCbcCbBaBaCaCbaAcaCcCbCCbCCcAcBcCCcCcccbBbaBbaCcAaaCcbcCcaaacaababaBBBbBBacaBbCABbABaaBabBcaBaAabbacbbCCBCcacCcAcbAcCcbBAbbACbCBBaabcbAAbbBBbbbCAaCABACcccabACbcCaABAbaCcaAacaBACCAcAACAbaAaCCbCAaBbCBCCaccAabAAabaBbAAbAcAbcaAaCCcBaCaCabBCACccABcBbaCAcbABcbaAaBAAAAbBCAabBBcCcaaaAaBBaCbBaBCccBCcbccabbCCaBcBcBacbACBBCcCBcABCCaCcbbACaCBBcbBcCBbBCaBCbaBCAabaacacACBaAcBcCaCacbCCacBBcBaBAaabAAbCCCCbcBbbCbCcbAcbcBaAaCcAbbAbCaABaCBcAaABAACCcaBccCCCcCCaaBAbcbAcBBcbCbbcccbBAAaBBAcBabbBAbcbcbbabcAacaAaaccabBaAABAcbCacbcbbbBABBBBCbcaCcCAbbccbAbbaBCAbAbBabaAbACaCAACcabaabacbbABbaBCbCbBCabbbcbbABAcabcbcbBcBacBbcBacBCBccaabACBaaBccCBcaCBcCBBBCbaBBCBccCBaBaaCCabBBacaBaaAbAcACccCbcCAcBaCBcbcCAaaCCbBcbBaAbcCcbAbAAbACbcccabACCabaabBBbCCACCBCaAbBbabBBAcaBaBbaaAbCAACabBacBAACaBCBacACcbACAcCBBCcaAbaaBCCAcCCabBAcAacCBacbCbCAAbCabaACcAaaacACCBBABAabcaCCAbcAbAAbbCbaCCcAbCBaaCcACBBBbcbbbACCcAAabaaaaCaCAcCcBAabccBaCbaBCBCaaCaccbcbBacAbabBAaCcBbaCAcCBaccAbcaCCcCAcaaaaAaBbCBbaBcaBaBabAbcbabBbBBBBAaACAacCCaAcbCccAcBCBBcBBcbACAbBbcCcbaBbcCBABcCCcBCCbACbCcbbAAAbCbbBCCCccAbBAcacAAABCAcacCbaCBAACcCCCAcacbccbbcaAbABbBCaCBBcaABaACcaAabAcAAcbCBAcaBbbbcCbABCcBAaAABbCaBcbBabACACaACBacaCBcCBbABCCbbBBaCCcaAbBCBbbbCBcAaBBCBCaACaaBBCcBCBAcaAABcABBcccaabcBCCBCaCAcbbbBCaaAabaBcBCbcCaBBCbBCCBBACacBcbaBacAaCBABbACbABBcccCBbabcABAbCBCBBbbbCaCaaAbBABacCBcBCBcBcBbCabCAcacBacbabBBBAbABcBbCaaCbCBBbacacACACbcAaaAccaABAbAbBCCbbaBBbBBBaAaBcBBCbbbCCbAAbAAbaACbAbBcCcbCCAAaaBBACACbCACCbBCABbBbbbABaAbABABabAaABbAaCABbaaBabAcbbaCCCCcCaBBbBaBCACACBAbbBbBbcbCCaAcCcbcbABABABaBAccCBCAAcAbabbAaBBabbAcABaAaBBAcCBCAbaABaCbBaACcaCcAaCAaccBbaACaCCBccaBAAaBcAbaAAABCcacCac'

combos = 0
anomalies = 0
for i in range(len(notes)):
    if notes[i] == 'a':
        mentors = 0
        
        start = i - 1000
        extraEnd = 0
        if i + 1001 > len(notes):
            end = len(notes)
            extraEnd = 2001 - len(notes) + start
        else:
            end = i + 1001

        for j in range(start, end):
            if notes[j] == 'A':
                mentors += 1
                if j < 0:
                    anomalies += 1
                    
        if extraEnd > 0:
            for j in range(extraEnd):
                if notes[j] == 'A':
                    mentors += 1
                    anomalies += 1
        combos += mentors

    elif notes[i] == 'b':
        mentors = 0
        
        start = i - 1000
        extraEnd = 0
        if i + 1001 > len(notes):
            end = len(notes)
            extraEnd = 2001 - len(notes) + start
        else:
            end = i + 1001

        for j in range(start, end):
            if notes[j] == 'B':
                mentors += 1
                if j < 0:
                    anomalies += 1
                    
        if extraEnd > 0:
            for j in range(extraEnd):
                if notes[j] == 'B':
                    mentors += 1
                    anomalies += 1
        combos += mentors

    elif notes[i] == 'c':
        mentors = 0
        
        start = i - 1000
        extraEnd = 0
        if i + 1001 > len(notes):
            end = len(notes)
            extraEnd = 2001 - len(notes) + start
        else:
            end = i + 1001

        for j in range(start, end):
            if notes[j] == 'C':
                mentors += 1
                if j < 0:
                    anomalies += 1
                    
        if extraEnd > 0:
            for j in range(extraEnd):
                if notes[j] == 'C':
                    mentors += 1
                    anomalies += 1
        combos += mentors

combos = combos * 1000
combos -= anomalies

print('Part 3 answer:', combos)














