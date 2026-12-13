import Foundation
import AppKit
// Regenerate with swift modes.swift on macOS.
let width=1140, height=718, scale=2
let bitmap=NSBitmapImageRep(bitmapDataPlanes:nil,pixelsWide:width*scale,pixelsHigh:height*scale,bitsPerSample:8,samplesPerPixel:4,hasAlpha:true,isPlanar:false,colorSpaceName:.deviceRGB,bytesPerRow:0,bitsPerPixel:0)!
let ctx=NSGraphicsContext(bitmapImageRep:bitmap)!
NSGraphicsContext.current=ctx
ctx.cgContext.scaleBy(x:CGFloat(scale),y:CGFloat(scale))
func color(_ h:Int)->NSColor {NSColor(srgbRed:Double((h>>16)&255)/255,green:Double((h>>8)&255)/255,blue:Double(h&255)/255,alpha:1)}
let ink=color(0x1A2236),muted=color(0x4E5A71),grid=color(0xDCE2EB),teal=color(0x007469),purple=color(0x76398E)
let H=CGFloat(height)
func label(_ text:String,_ x:CGFloat,_ y:CGFloat,_ sz:CGFloat,_ c:NSColor=ink,_ weight:NSFont.Weight = .regular,_ align:CGFloat=0){
    let attr:[NSAttributedString.Key:Any]=[.font:NSFont.systemFont(ofSize:sz,weight:weight),.foregroundColor:c]
    let size=(text as NSString).size(withAttributes:attr)
    (text as NSString).draw(at:NSMakePoint(x-size.width*align,H-y-size.height*0.5),withAttributes:attr)
}
func line(_ xy:[(CGFloat,CGFloat)],_ c:NSColor,_ w:CGFloat=1,_ dash:Bool=false){
    let path=NSBezierPath()
    for (i,q) in xy.enumerated(){let point=NSMakePoint(q.0,H-q.1); if i==0 {path.move(to:point)}else{path.line(to:point)}}
    path.lineWidth=w
    if dash{let lengths:[CGFloat]=[7,6];path.setLineDash(lengths,count:2,phase:0)}
    c.setStroke();path.stroke()
}
func dot(_ x:CGFloat,_ y:CGFloat,_ c:NSColor) {
    let p=NSBezierPath(ovalIn:NSMakeRect(x-5.5,H-y-5.5,11,11))
    c.setFill();p.fill();NSColor.white.setStroke();p.lineWidth=1.5;p.stroke()
}
NSColor.white.setFill(); NSBezierPath(rect:NSMakeRect(0,0,CGFloat(width),H)).fill()
let orange=color(0x9A5112),lt=color(0xF1F8F7),rp=color(0xF7F4FA)
func box(_ x:Double,_ y:Double,_ w:Double,_ h:Double,_ color:NSColor) {
    let b=NSBezierPath(roundedRect:NSMakeRect(x,H-y-h,w,h),xRadius:14,yRadius:14)
    color.setFill();b.fill()
}
label("两个临界端点，共同的最低余弦模",38,45,31,ink,.bold)
label("图示比较两套解析推导。横轴均已按各自的临界宽度归一化。",40,88,18,muted)
for i in 0...1 {
    let x=36.0+Double(i)*548.0,y=125.0
    let col = i==0 ? teal : purple
    box(x,y,520,500,i==0 ? lt:rp)
    label(i==0 ? "左端    随机环空间稳定子码" : "右端    对称侧信道辅助容量",x+24,y+36,22,col,.semibold)
    label(i==0 ? "p → 0.1838417503⁺    ·    码率超过 hashing" : "p → 0.25⁻    ·    辅助容量趋于零",x+24,y+70,16,muted)
    let mid=x+260, half=194.0,base=y+255
    line([(mid-half-18,base),(mid+half+18,base)],muted,1.1)
    line([(mid,base-134),(mid,base)],grid,1.2,true)
    line([(mid-half,base-134),(mid-half,base)],grid,1.2,true)
    line([(mid+half,base-134),(mid+half,base)],grid,1.2,true)
    func pt(_ z:Double)->(CGFloat,CGFloat){return(mid+half*z,base-118*cos(Double.pi*z/2))}
    let pts=(0...200).map{pt(Double($0)/100-1)}
    let a=NSBezierPath(); a.move(to:NSMakePoint(mid-half,H-base))
    for (u,v) in pts {a.line(to:NSMakePoint(u,H-v))}
    a.close();col.withAlphaComponent(0.08).setFill();a.fill()
    if i==0 {
        line(pts,col,1.4,true)
        for k in -9...9 {let (u,w)=pt(Double(k)/9)
            line([(u,base),(u,w)],col.withAlphaComponent(0.36),1.7)
            dot(u,w,col)}
    } else {line(pts,col,3.3);dot(mid-half,base,col);dot(mid+half,base,col)}
    label(i==0 ? "−T" : "−Ω",mid-half,base+20,16,muted,.medium,0.5)
    label("0",mid,base+20,16,muted,.medium,0.5)
    label(i==0 ? "T" : "Ω",mid+half,base+20,16,muted,.medium,0.5)
    label(i==0 ? "对数似然比  L" : "对数谱参数的 Fourier 频率  ω",mid,base+50,17,ink,.medium,0.5)
    line([(x+24,y+338),(x+496,y+338)],grid)
    label(i==0 ? "分支放大与似然扩散平衡" : "频率分辨率与解析衰减平衡",x+24,y+369,18,ink,.medium)
    label(i==0 ? "√(p − pₓ)  ln(1 / Δ)   →   1.010574…" : "√(¼ − p)  ln(1 / Qₛₛ)",x+24,y+410,22,col,.semibold)
    label(i==0 ? "Δ 是该码族的每位相干信息增益。" : "下极限至少 1.295115…，上极限至多 1.298110…",x+24,y+455,16,ink)
}
label("对无辅助容量 Q，左端给出可达下界，右端给出通用上界。",39,660,20,ink,.semibold)
label("两处仍缺相反方向的全编码证明。右端上界允许 Q 在 1/4 之前就归零。",40,693,16,muted)
ctx.flushGraphics()
try bitmap.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:"Double_BKT_Modes.png"))

