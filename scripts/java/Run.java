import java.io.*;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import javax.tools.*;

/** Compiles and runs small programs. A line of the input: id, source of one file, files for the program; everything in base64. */
public class Run {
    static final Base64.Decoder D = Base64.getDecoder();
    static class Src extends SimpleJavaFileObject {
        final String s;
        Src(String s) { super(URI.create("string:///P.java"), Kind.SOURCE); this.s = s; }
        public CharSequence getCharContent(boolean b) { return s; }
    }
    static class Out extends SimpleJavaFileObject {
        final ByteArrayOutputStream b = new ByteArrayOutputStream();
        Out(String n, Kind k) { super(URI.create("mem:///" + n.replace('.', '/') + k.extension), k); }
        public OutputStream openOutputStream() { return b; }
    }
    static class Mem extends ForwardingJavaFileManager<StandardJavaFileManager> {
        final Map<String, Out> m = new HashMap<>();
        Mem(StandardJavaFileManager f) { super(f); }
        public JavaFileObject getJavaFileForOutput(Location l, String n, JavaFileObject.Kind k, FileObject s) { Out o = new Out(n, k); m.put(n, o); return o; }
    }
    /** Thrown by T.k() inside of a loop that never ends. */
    static String text(String b) { return new String(D.decode(b), StandardCharsets.UTF_8); }

    public static void main(String[] a) throws Exception {
        JavaCompiler jc = ToolProvider.getSystemJavaCompiler();
        StandardJavaFileManager fm = jc.getStandardFileManager(null, null, null);
        PrintStream real = new PrintStream(new FileOutputStream(a[1]), false, "UTF-8");
        for (String line : Files.readAllLines(Paths.get(a[0]))) {
            String[] p = line.split("\t", -1);
            Mem mem = new Mem(fm);
            DiagnosticCollector<JavaFileObject> dc = new DiagnosticCollector<>();
            boolean ok = jc.getTask(null, mem, dc, List.of("-proc:none", "-nowarn", "-Xlint:none"), null, List.of(new Src(text(p[1])))).call();
            String res;
            if (!ok) {
                res = "!compile";
                for (Diagnostic<?> d : dc.getDiagnostics()) if (d.getKind() == Diagnostic.Kind.ERROR) { res += "\n" + d.getMessage(Locale.ENGLISH); break; }
            } else {
                List<Path> made = new ArrayList<>();
                if (!p[2].isEmpty()) for (String f : p[2].split(";")) { String[] q = f.split(":"); Path t = Paths.get(text(q[0])); Files.writeString(t, text(q[1])); made.add(t); }
                ByteArrayOutputStream b = new ByteArrayOutputStream();
                PrintStream old = System.out;
                System.setOut(new PrintStream(b, true, "UTF-8"));
                String end = "";
                try {
                    ClassLoader cl = new ClassLoader(Run.class.getClassLoader()) {
                        protected Class<?> findClass(String n) throws ClassNotFoundException {
                            Out o = mem.m.get(n); if (o == null) throw new ClassNotFoundException(n);
                            byte[] x = o.b.toByteArray(); return defineClass(n, x, 0, x.length);
                        }
                    };
                    var m = cl.loadClass("P").getDeclaredMethod("run"); m.setAccessible(true); m.invoke(null);
                } catch (java.lang.reflect.InvocationTargetException e) { end = "\n!" + e.getCause().getClass().getSimpleName(); }
                System.out.flush(); System.setOut(old);
                for (Path t : made) Files.deleteIfExists(t);
                res = b.toString("UTF-8") + end;
            }
            real.println(p[0] + "\t" + Base64.getEncoder().encodeToString(res.getBytes(StandardCharsets.UTF_8)));
        }
        real.close();
        System.exit(0);
    }
}
