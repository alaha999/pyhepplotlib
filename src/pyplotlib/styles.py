import ROOT


def pad_style(pad, rpad=None, pubstyle=False):
    left, right = (0.14, 0.05) if pubstyle else (0.105, 0.28)

    pad.SetLeftMargin(left)
    pad.SetRightMargin(right)
    pad.SetTopMargin(0.11)
    pad.SetBottomMargin(0.015 if rpad is not None else 0.13)
    pad.SetTicks(1, 1)

    if rpad is not None:
        rpad.SetLeftMargin(left)
        rpad.SetRightMargin(right)
        rpad.SetTopMargin(0.025)
        rpad.SetBottomMargin(0.35)
        rpad.SetTicks(1, 1)

    for p in (pad, rpad):
        if p is None: continue
        p.SetFrameLineWidth(3)
        p.SetFrameLineColor(ROOT.kBlack)
        
def stack_style(h, ylabel="Events"):
    h.GetYaxis().SetTitle(ylabel)
    h.GetYaxis().CenterTitle()

    h.GetXaxis().SetTitleFont(43)
    h.GetXaxis().SetTitleSize(0)
    h.GetXaxis().SetLabelFont(43)
    h.GetXaxis().SetLabelSize(0)
    h.GetXaxis().SetNdivisions(510)
    h.GetXaxis().SetTickSize(0.025)

    h.GetYaxis().SetTitleFont(43)
    h.GetYaxis().SetTitleSize(24)
    h.GetYaxis().SetTitleOffset(1.55)
    h.GetYaxis().SetLabelFont(43)
    h.GetYaxis().SetLabelSize(20)
    h.GetYaxis().SetNdivisions(510)
    h.GetYaxis().SetTickSize(0.020)

    h.SetTitle("")
    
def ratio_style(h, xlabel="X", ylabel="obs/exp"):
    h.GetXaxis().SetTitle(xlabel)
    h.GetYaxis().SetTitle(ylabel)
    h.GetXaxis().CenterTitle()
    h.GetYaxis().CenterTitle()

    h.GetXaxis().SetTitleFont(43)
    h.GetXaxis().SetTitleSize(26)
    h.GetXaxis().SetTitleOffset(1.15)
    h.GetXaxis().SetLabelFont(43)
    h.GetXaxis().SetLabelSize(21)
    h.GetXaxis().SetNdivisions(510)
    h.GetXaxis().SetTickSize(0.055)

    h.GetYaxis().SetTitleFont(43)
    h.GetYaxis().SetTitleSize(24)
    h.GetYaxis().SetTitleOffset(1.55)
    h.GetYaxis().SetLabelFont(43)
    h.GetYaxis().SetLabelSize(20)
    h.GetYaxis().SetNdivisions(505)
    h.GetYaxis().SetTickSize(0.020)

    h.SetTitle("")        

def hist2d_style(h, xlabel, ylabel, zlabel):

    h.SetTitle("")

    for axis, title in (
        (h.GetXaxis(), xlabel),
        (h.GetYaxis(), ylabel),
        (h.GetZaxis(), zlabel),
    ):
        axis.SetTitle(title)

        axis.SetTitleFont(43)
        axis.SetLabelFont(43)

        axis.SetTitleSize(23)
        axis.SetLabelSize(18)

        axis.SetTickSize(0.035)

    h.GetXaxis().SetTitleOffset(1.15)
    h.GetYaxis().SetTitleOffset(1.40)
    h.GetZaxis().SetTitleOffset(1.25)    

def legend_style(legend):
    legend.SetTextFont(42)
    legend.SetFillStyle(0)
    legend.SetBorderSize(0)
    legend.SetTextSize(0.04)

def cms_labels():
    experiment = ROOT.TLatex()
    experiment.SetNDC(True)
    experiment.SetTextFont(63)
    experiment.SetTextSize(30)
    experiment.SetTextAlign(11)

    extra = ROOT.TLatex()
    extra.SetNDC(True)
    extra.SetTextFont(53)
    extra.SetTextSize(22)
    extra.SetTextAlign(11)

    lumi = ROOT.TLatex()
    lumi.SetNDC(True)
    lumi.SetTextFont(43)
    lumi.SetTextSize(22)
    lumi.SetTextAlign(31)

    return experiment, extra, lumi

def atlas_labels():
    experiment = ROOT.TLatex()
    experiment.SetNDC(True)
    experiment.SetTextFont(73)
    experiment.SetTextSize(30)
    experiment.SetTextAlign(11)

    extra = ROOT.TLatex()
    extra.SetNDC(True)
    extra.SetTextFont(43)
    extra.SetTextSize(24)
    extra.SetTextAlign(11)

    lumi = ROOT.TLatex()
    lumi.SetNDC(True)
    lumi.SetTextFont(43)
    lumi.SetTextSize(22)
    lumi.SetTextAlign(11)

    return experiment, extra, lumi

def scale_axis_fonts(h, scale=1.0, ratio=False):
    x, y = h.GetXaxis(), h.GetYaxis()

    x.SetTitleSize((26 if ratio else 0) * scale)
    x.SetLabelSize((21 if ratio else 0) * scale)
    y.SetTitleSize(24 * scale)
    y.SetLabelSize(20 * scale)

    x.SetTitleOffset(1.15)
    y.SetTitleOffset(1.55)

def graph_style(
    graph,
    xlabel="X",
    ylabel="Y",
    hide_x=False
):
    """Style graph axes."""

    graph.SetTitle("")

    xaxis = graph.GetXaxis()
    yaxis = graph.GetYaxis()

    xaxis.SetTitle(xlabel)
    yaxis.SetTitle(ylabel)

    xaxis.CenterTitle()
    yaxis.CenterTitle()

    xaxis.SetTitleFont(43)
    yaxis.SetTitleFont(43)

    xaxis.SetTitleSize(20)
    yaxis.SetTitleSize(18)

    xaxis.SetLabelFont(43)
    yaxis.SetLabelFont(43)

    xaxis.SetLabelSize(0 if hide_x else 15)
    yaxis.SetLabelSize(15)

    xaxis.SetTitleOffset(1.2)
    yaxis.SetTitleOffset(1.7)

    xaxis.SetNdivisions(513)
    yaxis.SetNdivisions(510)

    if hide_x:
        xaxis.SetTitle("")    
