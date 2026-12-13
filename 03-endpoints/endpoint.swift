import Foundation
import AppKit
// Regenerate with swift endpoint.swift on macOS.
let width=1040, height=662, scale=2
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
label("反可降解端点附近，旧公式超过了容量上界",45,42,30,ink,.semibold)
label("横轴越向右，噪声越接近 1/4。纵轴每下降一格，速率缩小 100 亿倍。",46,87,17,muted)
let left=106.0,right=986.0,top=160.0,bottom=538.0
func X(_ v:Double)->Double{left+(right-left)*(v-8.6)/1.5}
func Y(_ v:Double)->Double{top+(bottom-top)*(-10-v)/45}
for k in stride(from:10,through:50,by:10){
    let y=Y(-Double(k));line([(left,y),(right,y)],grid)
    label("−\(k)",left-16,y,15,muted,.regular,1)
}
for k in stride(from:86,through:100,by:2) {
    let v=Double(k)/10,x=X(v)
    if k != 100 {line([(x,top),(x,bottom)],grid,0.7)}
    label(String(format:"%.1f",v),x,bottom+21,15,muted,.regular,0.5)
}
line([(left,top),(left,bottom),(right,bottom)],muted,1.2)
label("log₁₀ 速率（量子比特 / 次）",43,131,16,muted,.medium)
line([(480,130),(522,130)],purple,3,true);label("旧闭式（★）",530,130,17,purple,.medium)
line([(707,130),(749,130)],teal,3); label("新上界（U）",759,130,17,teal,.medium)
func old(_ v:Double)->Double{
    let a=0.02020809128134737,b=0.20751874963942185,r=a/b,e=pow(10.0,-v)
    let w=(e*log(9)+(0.25-e)*log1p(-4*e)+(0.75+e)*log1p(4*e/3))/log(2.0)/(a+b)
    let z=sqrt(1-w),y=w/(z*(1+z)),h=2*r*y
    let val=b*(1-w)*(r*y*y+h*h*(0.5-h*(1.0/6.0-h/24.0)))
    return log10(val)
}
func up(_ v:Double)->Double {log10(48000.0)-v-pow(10.0,v/2)/(1024*log(10.0))}
let vs=(0...750).map{8.6+Double($0)/500}
line([(X(10),top),(X(10),bottom)],muted,1,true)
line(vs.map{(X($0),Y(old($0)))},purple,3.3,true)
line(vs.map{(X($0),Y(up($0)))},teal,3.3)
dot(X(10),Y(old(10)),purple); dot(X(10),Y(up(10)),teal)
label("1.170 × 10⁻²⁰",X(10)-16,Y(old(10))-22,18,purple,.semibold,1)
label("1.861 × 10⁻⁴⁸",X(10)-16,Y(up(10)),18,teal,.semibold,1)
label("−log₁₀ ε      （ε = 1/4 − p）",(left+right)/2,598,18,ink,.medium,0.5)
label("两条曲线分别表示旧猜想和研究稿中的解析上界，绿色曲线给出真实容量的上限。",46,635,15,muted)
ctx.flushGraphics()
try bitmap.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:"endpoint.png"))

