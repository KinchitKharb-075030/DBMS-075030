import pandas as pd,random,datetime as dt
random.seed(42);import os
H=os.path.dirname(os.path.abspath(__file__));U=H+'/seed/';O=H+'/raw/'
d=pd.read_csv(U+'doctors__1_.csv',dtype=str);p=pd.read_csv(U+'patients__1_.csv',dtype=str).rename(columns={'id':'_id'})
R={'General Physician':['Fever','Seasonal flu','Headache','General health checkup','Blood pressure review'],
'Cardiologist':['Heart checkup','Chest discomfort','Palpitations','ECG follow-up'],
'Dermatologist':['Skin irritation','Acne consultation','Skin allergy','Rash evaluation'],
'Pediatrician':['Child wellness checkup','Vaccination consultation','Child fever'],
'Orthopedic':['Knee pain','Back pain','Shoulder pain','Joint stiffness'],
'Gastroenterologist':['Stomach pain','Acidity','Indigestion'],
'Neurologist':['Migraine','Dizziness','Numbness in hands'],
'ENT':['Ear pain','Sore throat','Sinus problem'],
'Psychiatrist':['Anxiety','Sleep problem','Stress counselling']}
ref=dt.date(2026,12,17)
days=[x for x in (dt.date(2026,7,1)+dt.timedelta(i) for i in range(200)) if x.weekday()!=6]
times=['09:00','09:30','10:00','10:30','11:00','11:30','14:00','14:30','15:00','15:30']
docs=d.to_dict('records');pats=p.to_dict('records');used=set();a=[]
# every doctor and patient appears at least once
order=[x['_id'] for x in pats]+[random.choice(pats)['_id'] for _ in range(110)];random.shuffle(order)
age={x['_id']:int(x['age']) for x in pats};cnt={x['_id']:0 for x in docs}
for pid in order:
    el=[x for x in docs if (x['specialization']!='Pediatrician' or age[pid]<16) and (age[pid]>=16 or x['specialization'] in('Pediatrician','ENT','Dermatologist'))]
    low=min(cnt[x['_id']] for x in el)
    doc=random.choice([x for x in el if cnt[x['_id']]<=low+2])
    while True:
        day,t=random.choice(days),random.choice(times)
        if (doc['_id'],day,t) not in used and (pid,day,t) not in used: break
    used|={(doc['_id'],day,t),(pid,day,t)};cnt[doc['_id']]+=1
    st=random.choices(['Completed','Cancelled'],[85,15])[0] if day<ref else random.choices(['Scheduled','Cancelled'],[85,15])[0]
    a.append(dict(patientId=pid,doctorId=doc['_id'],appointmentDate=day,appointmentTime=t,reason=random.choice(R[doc['specialization']]),status=st,fee=doc['consultationFee']))
a.sort(key=lambda r:(r['appointmentDate'],r['appointmentTime']))
a=pd.DataFrame([{'_id':f'A{i:03d}',**r} for i,r in enumerate(a,1)]).astype(str)
assert set(a.doctorId)==set(d._id) and set(a.patientId)==set(p._id) and len(a)==150
log=[]
def put(df,name,i,col,val):
    log.append((name,df.at[i,'_id'],col,df.at[i,col],val));df.at[i,col]=val
put(d,'doctors',4,'specialization','cardiologist');put(d,'doctors',6,'specialization','Dermatolgist')
for i,v in [(2,'M'),(7,'female'),(11,'male')]:
    put(p,'patients',i,'gender',v if p.at[i,'gender'][0].lower()==v[0].lower() else p.at[i,'gender'].lower())
put(p,'patients',14,'age','250');put(p,'patients',22,'age','-5')
for i in (9,27,33):put(p,'patients',i,'phone','')
for i in (17,30):put(p,'patients',i,'city','')
S=random.sample(range(150),17)
for i in S[:5]:put(a,'appointments',i,'status',a.at[i,'status'].lower())
for i in S[5:9]:put(a,'appointments',i,'fee','Rs '+a.at[i,'fee'])
for i in S[9:13]:put(a,'appointments',i,'appointmentDate',dt.date.fromisoformat(a.at[i,'appointmentDate']).strftime('%d/%m/%Y'))
for i in S[13:]:put(a,'appointments',i,'patientId','P'+a.at[i,'patientId'][2:])
dup=random.sample([i for i in range(150) if i not in S],3)
for i in dup:log.append(('appointments',a.at[i,'_id'],'full row','1 copy','2 copies'))
a=pd.concat([a,a.loc[dup]]).sort_values('_id',kind='stable')
a.insert(3,'appointmentDateTime',a.appointmentDate+' '+a.appointmentTime)
a=a.drop(columns=['appointmentDate','appointmentTime'])
d.to_csv(O+'doctors.csv',index=False);p.to_csv(O+'patients.csv',index=False);a.to_csv(O+'appointments.csv',index=False)
