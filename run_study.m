% Academic simulation only. Run from the repository root in MATLAB R2024b.
Gb = 90; Ib = 15; k1 = 0.01; k2 = 0.05; k3 = 0.0005;
n = 0.1; gamma = 0.01; r = 100; Ki = 0; Kaw = 1;
% Workspace settings first, then the proportional gain inferred from saved signals.
for Kp = [0.001 0.003]
    result = sim('untitled1', 'StopTime', '100', 'ReturnWorkspaceOutputs', 'on');
    gLog = result.get('G_out');
    uLog = result.get('u_out');
    if isa(gLog,'timeseries'), gLog = gLog.Data; end
    if isa(uLog,'timeseries'), uLog = uLog.Data; end
    if isstruct(gLog), gLog = gLog.signals.values; end
    if isstruct(uLog), uLog = uLog.signals.values; end
    fprintf('Kp %.3f | peak G %.3f | final G %.3f | max u %.4f\n', ...
        Kp, max(gLog(:)), gLog(end), max(uLog(:)));
end
