"""Tesis 11 y 12. Contrafactuales sintéticos, CRC/mes; no estimaciones causales."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm

def run(root=Path('.')):
    root=Path(root); r=root/'resultados'; g=r/'figuras'; g.mkdir(parents=True,exist_ok=True)
    base=pd.read_csv(r/'comparacion_calibracion.csv').iloc[1]; p0=float(base.P); n=20; cap=1000.; F=float(base.CF); q0=float(base.q); d=5.; c=p0-2*d*q0; A=p0+float(base.Q); D=d/n; K=n*cap; FT=n*F
    figs=[]; tables=[]; checks=[]
    def save(name,rows):
        df=pd.DataFrame(rows); df.to_csv(r/(name+'.csv'),index=False); tables.append(name); return df
    def check(name,condition):
        assert condition,name; checks.append(dict(prueba=name,resultado='APROBADA'))
    def fig(name,title,x,y):
        f,ax=plt.subplots(figsize=(9,5)); ax.set(title=title,xlabel=x,ylabel=y); ax.grid(alpha=.16); ax.spines[['top','right']].set_visible(False); return f,ax
    def finish(f,ax,name,legend=True):
        if legend: ax.legend(frameon=False,fontsize=9)
        f.tight_layout(); f.savefig(g/(name+'.png'),dpi=200); f.savefig(g/(name+'.svg')); figs.append(name); plt.close(f)
    def sector(Q,P,F0=FT,c0=c,d0=D,rev=None,cs=None):
        Q=float(Q); P=float(P); it=P*Q if rev is None else rev; cv=c0*Q+d0*Q*Q; cs=(A-P)*Q/2 if cs is None else cs; ep=it-cv; pi=ep-F0
        return dict(Q=Q,P=P,IT=it,CV=cv,CF=F0,CT=cv+F0,beneficio=pi,CS=cs,PS=ep,bienestar=cs+pi,CMg=c0+2*d0*Q)
    qc=np.clip((A-c)/(1+2*D),0,K); qm=np.clip((A-c)/(2+2*D),0,K)
    C=sector(qc,A-qc); M=sector(qm,A-qm); PD=sector(qc,A-qc,rev=A*qc-qc**2/2,cs=0)
    def labeled(label,x): return {'regimen':label,**x}
    mon=save('v4_monopolio',[labeled('Competencia perfecta',C),labeled('Monopolio precio único',M),labeled('Discriminación perfecta',PD)])
    dwl=C['bienestar']-M['bienestar']; check('T11: igualdad P=CMg competitiva',np.isclose(C['P'],C['CMg'])); check('T11: IMg=CMg monopolio',np.isclose(A-2*qm,M['CMg'])); check('T11: pérdida de bienestar',np.isclose(dwl,(qc-qm)*(M['P']-M['CMg'])/2)); check('T11: discriminación perfecta, cantidad eficiente',np.isclose(PD['bienestar'],C['bienestar'])); check('T11: demanda elástica en óptimo',M['P']/qm>1)
    x=np.linspace(0,K,401); f,ax=fig('','Monopolio y competencia perfecta','Producción sectorial (VM-mes)','CRC por VM-mes'); ax.plot(x,A-x,label='Demanda'); ax.plot(x,A-2*x,label='Ingreso marginal'); ax.plot(x,c+2*D*x,label='Costo marginal'); mask=(x>=qm)&(x<=qc); ax.fill_between(x,A-x,c+2*D*x,where=mask,alpha=.26,label='Pérdida irrecuperable'); ax.scatter([qm,qc,qm],[M['P'],C['P'],M['CMg']],zorder=5); ax.set_ylim(0,A*1.06); finish(f,ax,'14a_monopolio_equilibrio')
    f,ax=fig('','Excedentes y bienestar por estructura','Régimen sectorial','Millones de CRC/mes'); xx=np.arange(3); ax.bar(xx-.25,mon.CS/1e6,.25,label='Excedente consumidor'); ax.bar(xx,mon.beneficio/1e6,.25,label='Beneficio neto'); ax.bar(xx+.25,mon.bienestar/1e6,.25,label='Bienestar neto'); ax.set_xticks(xx,['Competencia','Monopolio','Discr. perfecta']); finish(f,ax,'14b_monopolio_bienestar')
    # Dos segmentos con interceptos distintos, pendientes 2. Sin reventa, tecnología común.
    ai=np.array([A+4000,A-4000]); bi=np.array([2.,2.]); Qd=sum((ai-c)/(2*bi))/(1+2*D*sum(1/(2*bi))); mc=c+2*D*Qd; qi=(ai-mc)/(2*bi); pi=ai-bi*qi; qu=(ai-M['P'])/bi; pu=np.full(2,M['P']); seg=save('v4_segmentos',[dict(regimen=reg,segmento=lab,Q=q,P=price,CS=b*q*q/2,IT=price*q) for reg,qs,ps in [('Precio único',qu,pu),('Segmentado',qi,pi)] for lab,q,price,b in zip(['Alta disposición','Baja disposición'],qs,ps,bi)]); segsum=[]
    for reg,df in seg.groupby('regimen',sort=False):
        z=sector(df.Q.sum(),0,rev=df.IT.sum(),cs=df.CS.sum()); z['P']=z['IT']/z['Q']; segsum.append(labeled(reg,z))
    sg=save('v4_segmentos_resumen',segsum); check('T11: ingresos marginales iguales por segmento',np.allclose(ai-2*bi*qi,mc)); check('T11: segmentación no reduce beneficio',sg.beneficio.iloc[1]>=sg.beneficio.iloc[0]); f,ax=fig('','Discriminación de precios por segmento','Segmento','Precio (CRC/VM-mes)'); xx=np.arange(2); ax.bar(xx-.18,pu,.36,label='Precio único'); ax.bar(xx+.18,pi,.36,label='Segmentado'); ax.set_xticks(xx,['Alta disposición','Baja disposición']); finish(f,ax,'14c_discriminacion')
    # Tecnología natural alternativa (subaditiva), no diagnóstico empírico de la industria.
    fn=60e6; cn=12000.; z=A-cn; qe=min(K,z); qn=min(K,z/2); qa=(z+np.sqrt(z*z-4*fn))/2; qcap=A-17000
    reg=save('v4_regulacion',[labeled(label,sector(q,A-q,fn,cn,0)) for label,q in [('Sin regulación',qn),('Costo marginal',qe),('Costo medio',qa),('Precio tope 17000',qcap)]]); check('T11: costo medio cubre costos',abs(reg.beneficio.iloc[2])<.01); check('T11: costo marginal requiere subsidio',np.isclose(reg.beneficio.iloc[1],-fn)); check('T11: tecnología natural subaditiva',fn+cn*10000<2*fn+cn*10000)
    f,ax=fig('','Monopolio natural: regulación y recuperación de costos','Producción sectorial (VM-mes)','CRC por VM-mes'); x=np.linspace(2500,K,300); ax.plot(x,A-x,label='Demanda'); ax.plot(x,A-2*x,label='Ingreso marginal'); ax.plot(x,cn+0*x,label='Costo marginal'); ax.plot(x,cn+fn/x,label='Costo medio'); ax.axhline(17000,ls=':',label='Precio tope'); ax.scatter(reg.Q,reg.P,zorder=6); ax.set_ylim(0,40000); finish(f,ax,'14d_regulacion_natural')
    rent=save('v4_rentas',[dict(fraccion=t,gasto_real=t*M['beneficio'],beneficio=M['beneficio']*(1-t),bienestar=M['bienestar']-t*M['beneficio']) for t in [0,.25,.5,.75,1]]); check('T11: disipación total de renta',abs(rent.beneficio.iloc[-1])<.01)
    # T12: demanda residual de firma, no demanda sectorial. Libre entrada teórica.
    b=5.; aLR=c+2*np.sqrt(F*(d+b)); qe_f=min(cap,np.sqrt(F/d))
    def firm(a,b=5.,extra=0.):
        q=float(np.clip((a-c)/(2*(b+d)),0,cap)); p=a-b*q; cv=c*q+d*q*q; cf=F+extra; mc=c+2*d*q; return dict(a=a,b=b,CF=cf,q=q,P=p,CMg=mc,CTMe=(cf+cv)/q if q else np.nan,beneficio=p*q-cv-cf,markup=p-mc,escala_eficiente=min(cap,np.sqrt(cf/d)),capacidad_ociosa=cap-q)
    sr=firm(23000); loss=firm(18000); lr=firm(aLR); mc=save('v4_competencia_monopolistica',[labeled('Corto plazo: beneficio',sr),labeled('Corto plazo: pérdida',loss),labeled('Largo plazo: libre entrada',lr)]); check('T12: beneficio nulo LP',abs(lr['beneficio'])<.01); check('T12: tangencia P=CTMe LP',np.isclose(lr['P'],lr['CTMe'])); check('T12: IMg=CMg LP',np.isclose(aLR-2*b*lr['q'],lr['CMg'])); check('T12: exceso de capacidad económica',lr['q']<qe_f); check('T12: margen positivo no equivale a beneficio',lr['markup']>0)
    f,ax=fig('','Competencia monopolística: corto y largo plazo','Producción de AXIOM (VM-mes)','CRC por VM-mes'); x=np.linspace(100,cap,400); ax.plot(x,c+2*d*x,label='CMg'); ax.plot(x,F/x+c+d*x,label='CTMe'); ax.plot(x,23000-b*x,label='Demanda CP'); ax.plot(x,aLR-b*x,label='Demanda LP'); ax.plot(x,aLR-2*b*x,ls='--',label='IMg LP'); ax.scatter([sr['q'],lr['q'],qe_f],[sr['P'],lr['P'],c+2*d*qe_f],zorder=6); ax.axvspan(lr['q'],qe_f,alpha=.10,label='Exceso de capacidad'); ax.set_ylim(0,32000); finish(f,ax,'15a_competencia_monopolistica')
    ad=save('v4_publicidad',[labeled('Sin publicidad',firm(23000)),labeled('AXIOM anuncia',firm(24800,5,300000)),labeled('Publicidad generalizada',firm(20000,3,300000))]); check('T12: costo fijo publicidad no altera CMg a q dado',np.isclose(ad.CMg.iloc[0],c+2*d*ad.q.iloc[0])); check('T12: publicidad generalizada reduce margen en escenario',ad.markup.iloc[2]<ad.markup.iloc[0]); f,ax=fig('','Publicidad: efectos sobre margen y beneficio','Escenario','CRC por VM-mes'); xx=np.arange(3); ax.bar(xx-.18,ad.P,.36,label='Precio'); ax.bar(xx+.18,ad.CMg,.36,label='Costo marginal'); ax.set_xticks(xx,['Sin publicidad','Individual','Generalizada']); finish(f,ax,'15b_publicidad')
    evo=save('v4_innovacion',[dict(mes=t,**firm(aLR+4000*np.exp(-t/6),5,450000)) for t in range(25)]); check('T12: imitación erosiona beneficio',evo.beneficio.is_monotonic_decreasing); f,ax=fig('','Innovación e imitación: ventaja temporal','Mes desde lanzamiento','Beneficio económico (millones CRC/mes)'); ax.plot(evo.mes,evo.beneficio/1e6,label='Innovación + imitación'); ax.axhline(0,color='black',lw=1); finish(f,ax,'15c_innovacion')
    ds=np.linspace(0,6000,61); fs=np.linspace(0,1500000,61); records=[dict(diferenciacion=x,costo_adicional=y,**firm(aLR+x,5,y)) for y in fs for x in ds]; front=save('v4_frontera_diferenciacion',records); f,ax=fig('','Frontera de viabilidad por diferenciación','Aumento de disposición a pagar (CRC/VM-mes)','Costo fijo adicional (millones CRC/mes)'); Z=front.beneficio.to_numpy().reshape(len(fs),len(ds))/1e6; im=ax.pcolormesh(ds,fs/1e6,Z,cmap='RdBu',norm=TwoSlopeNorm(vcenter=0,vmin=Z.min(),vmax=Z.max()),shading='auto'); ax.contour(ds,fs/1e6,Z,levels=[0],colors='black',linewidths=1.5); f.colorbar(im,ax=ax,label='Beneficio económico (millones CRC/mes)'); finish(f,ax,'15d_frontera_diferenciacion',False); check('T12: frontera contiene ganancias y pérdidas',Z.min()<0<Z.max())
    # Inversión óptima: retorno marginal decreciente, criterio privado vs social ilustrativo.
    invest=save('v4_inversion',[dict(inversion_crc=t,**firm(aLR+5000*(1-np.exp(-t/600000)),5,t)) for t in np.linspace(0,2000000,201)]); best=invest.loc[invest.beneficio.idxmax()]; f,ax=fig('','Inversión en calidad: beneficio neto incremental','Inversión mensual (millones CRC)','Beneficio (millones CRC/mes)'); ax.plot(invest.inversion_crc/1e6,invest.beneficio/1e6,label='Beneficio privado'); ax.scatter([best.inversion_crc/1e6],[best.beneficio/1e6],label='Máximo en malla'); finish(f,ax,'15e_inversion_calidad'); check('T12: óptimo de malla no inferior a inversión nula',best.beneficio>=invest.beneficio.iloc[0]);
    # Actualizar catálogo sin eliminar entradas anteriores.
    cat=pd.read_csv(r/'catalogo_figuras.csv'); cat=cat[~cat.figura.isin(figs)]; cat=pd.concat([cat,pd.DataFrame(dict(figura=figs,png=['resultados/figuras/'+v+'.png' for v in figs],svg=['resultados/figuras/'+v+'.svg' for v in figs]))],ignore_index=True); cat.to_csv(r/'catalogo_figuras.csv',index=False)
    v=pd.read_csv(r/'validaciones.csv'); new=pd.DataFrame(checks); v=v[~v.iloc[:,0].isin(new.prueba)]; new.columns=v.columns; pd.concat([v,new],ignore_index=True).to_csv(r/'validaciones.csv',index=False)
    # Catalogar las tablas y variables nuevas con sus hashes.
    import hashlib
    cats=[]; fields=[]
    for file in sorted(list((root/'datos').glob('*.csv'))+list(r.glob('*.csv'))):
        if file.stem in ('catalogo_datos','perfil_variables','catalogo_figuras'):continue
        df=pd.read_csv(file); rel=str(file.relative_to(root)); cats.append(dict(archivo=rel,filas=len(df),columnas=len(df.columns),sha256=hashlib.sha256(file.read_bytes()).hexdigest(),tipo='entrada' if file.parent==root/'datos' else 'resultado'))
        for col in df: fields.append(dict(archivo=rel,variable=col,tipo_detectado=str(df[col].dtype),nulos=int(df[col].isna().sum()),unicos=int(df[col].nunique()),unidad_orientativa='ver notebook'))
    pd.DataFrame(cats).to_csv(r/'catalogo_datos.csv',index=False); pd.DataFrame(fields).to_csv(r/'perfil_variables.csv',index=False)
    print(f'{len(figs)} figuras nuevas; {len(tables)} tablas nuevas; {len(checks)} pruebas nuevas aprobadas. DWL: {dwl:,.2f} CRC.')
    return mon,mc,reg,ad
if __name__=='__main__': run()
