## emit benchmark: style_seqs_flow_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner100-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner100-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner100: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner100: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner100-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                      emit benchmark: style_seqs_flow_outer1000_inner100                      |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  350.58 |  72.85x | 7184.76% |          1.12 |       0.01x |     -98.63% |
| ryml.tree         |  377.19 |  78.38x | 7737.70% |          1.04 |       0.01x |     -98.72% |
| fyaml_str_reserve |   35.57 |   7.39x |  639.22% |         11.05 |       0.14x |     -86.47% |
| fyaml_str         |   35.30 |   7.34x |  633.55% |         11.13 |       0.14x |     -86.37% |
| fyaml_ostream     |   29.60 |   6.15x |  515.15% |         13.28 |       0.16x |     -83.74% |
| yamlcpp_          |    4.81 |   1.00x |    0.00% |         81.66 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

