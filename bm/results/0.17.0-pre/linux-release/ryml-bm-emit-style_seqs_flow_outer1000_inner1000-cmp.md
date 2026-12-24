## emit benchmark: style_seqs_flow_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner1000-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner1000-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner1000: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner1000: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner1000-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                     emit benchmark: style_seqs_flow_outer1000_inner1000                      |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  353.17 |  81.13x | 8012.53% |         11.03 |       0.01x |     -98.77% |
| ryml.tree         |  276.08 |  63.42x | 6241.74% |         14.10 |       0.02x |     -98.42% |
| fyaml_str_reserve |   21.33 |   4.90x |  390.02% |        182.54 |       0.20x |     -79.59% |
| fyaml_str         |   21.44 |   4.92x |  392.45% |        181.64 |       0.20x |     -79.69% |
| fyaml_ostream     |   19.17 |   4.40x |  340.32% |        203.14 |       0.23x |     -77.29% |
| yamlcpp_          |    4.35 |   1.00x |    0.00% |        894.47 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

