## emit benchmark: cjk-plain

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-cjk-plain-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-cjk-plain-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: cjk-plain

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-cjk-plain-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-cjk-plain-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-plain: MB/s](./ryml-bm-emit-cjk-plain-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-cjk-plain-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-cjk-plain: CPU time](./ryml-bm-emit-cjk-plain-cmp-cpu_time_ms.png)](./ryml-bm-emit-cjk-plain-cmp-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------+
|                                   emit benchmark: cjk-plain                                   |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt         | 1187.26 | 148.55x | 14754.59% |          0.26 |       0.01x |     -99.33% |
| ryml.tree         | 1450.18 | 181.44x | 18044.18% |          0.22 |       0.01x |     -99.45% |
| fyaml_str_reserve |   62.07 |   7.77x |   676.64% |          5.04 |       0.13x |     -87.12% |
| fyaml_str         |   62.03 |   7.76x |   676.09% |          5.05 |       0.13x |     -87.11% |
| fyaml_ostream     |   60.96 |   7.63x |   662.65% |          5.14 |       0.13x |     -86.89% |
| yamlcpp_          |    7.99 |   1.00x |     0.00% |         39.17 |       1.00x |       0.00% |
+-------------------+---------+---------+-----------+---------------+-------------+-------------+
```

