## emit benchmark: style_seqs_flow_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_flow_outer1000_inner10-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_flow_outer1000_inner10-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_flow_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner10: MB/s](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_flow_outer1000_inner10: CPU time](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_flow_outer1000_inner10-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                      emit benchmark: style_seqs_flow_outer1000_inner10                       |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  314.98 |  60.28x | 5927.75% |          0.14 |       0.02x |     -98.34% |
| ryml.tree         |  322.20 |  61.66x | 6065.87% |          0.13 |       0.02x |     -98.38% |
| fyaml_str_reserve |   37.03 |   7.09x |  608.67% |          1.16 |       0.14x |     -85.89% |
| fyaml_str         |   37.55 |   7.19x |  618.65% |          1.14 |       0.14x |     -86.09% |
| fyaml_ostream     |   30.37 |   5.81x |  481.24% |          1.41 |       0.17x |     -82.80% |
| yamlcpp_          |    5.23 |   1.00x |    0.00% |          8.21 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

